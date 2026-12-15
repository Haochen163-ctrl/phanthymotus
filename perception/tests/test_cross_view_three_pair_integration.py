"""Loopback MCP and Core with simulated capture, VOP, ROS and in-memory config."""
import asyncio
import importlib.util
import json
import logging
import socket
import subprocess
from pathlib import Path
import sys
import threading
import time
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import AsyncMock, Mock, patch
import zlib

from plugins.cross_view_object_consistency import NAME, CrossViewObjectConsistencyPlugin
from test_cross_view_object_consistency import frame, pair_config, wire, PAIRS

ROOT = Path(__file__).resolve().parents[2]
CORE = ROOT / "agent-core/src"


class SimNode:
    def __init__(self, name):
        self.name = name
        self.subscriptions = {}
        self.outputs = []

    def create_subscription(self, kind, topic, callback, qos):
        self.subscriptions[topic] = callback

    def create_publisher(self, kind, topic, qos):
        return SimpleNamespace(publish=lambda msg: self.outputs.append(json.loads(msg.data)))

    def create_timer(self, interval, callback):
        self.tick = callback

    def destroy_node(self):
        self.subscriptions.clear()


def ros_modules():
    return {"rclpy": ModuleType("rclpy"), "rclpy.executors": ModuleType("rclpy.executors"),
            "rclpy.node": SimpleNamespace(Node=SimNode),
            "rclpy.qos": SimpleNamespace(qos_profile_sensor_data=object()),
            "sensor_msgs.msg": SimpleNamespace(CompressedImage=SimpleNamespace),
            "std_msgs.msg": SimpleNamespace(String=SimpleNamespace)}


class SimCapture:
    def __init__(self, camera):
        self.camera = camera
        self.sequence = 0

    def read(self, stamp):
        self.sequence += 1
        source = frame(self.camera, stamp, self.sequence)
        sec, ns = divmod(stamp, 10**9)
        header = SimpleNamespace(frame_id=source["frame_id"], stamp=SimpleNamespace(sec=sec, nanosec=ns))
        return SimpleNamespace(header=header, data=b"simulated", format="jpeg")


class SimVOP:
    calls = 0

    def detect(self, rgb):
        self.calls += 1
        header = rgb.header
        source = dict(frame_id=header.frame_id,
                      stamp_ns=header.stamp.sec * 10**9 + header.stamp.nanosec)
        return SimpleNamespace(data=json.dumps(dict(source=source, source_size=[640, 480], objects=[])))


class SimGraph:
    def __init__(self):
        self.nodes = []
        self.sources = {c: SimCapture(c) for c in "abc"}
        self.vops = {c: SimVOP() for c in self.sources}
        self.depth = zlib.compress(b"\xe8\x03" * (640 * 480))

    def add_node(self, node):
        self.nodes.append(node)

    def remove_node(self, node):
        self.nodes.remove(node)

    def replay(self):
        start = time.perf_counter()
        stamp = time.time_ns()
        for camera, source in self.sources.items():
            rgb = source.read(stamp)
            objects = self.vops[camera].detect(rgb)
            depth = SimpleNamespace(header=rgb.header, data=self.depth, format="16UC1; compressedDepth zlib")
            for node in self.nodes:
                for role, msg in (("rgb", rgb), ("objects", objects), ("depth", depth)):
                    callback = node.subscriptions.get(f"/{camera}/{role}")
                    if callback:
                        callback(msg)
        for node in self.nodes:
            node.tick()
        return (time.perf_counter() - start) * 1000


class Control:
    """Local test coordination only. MCP uses its own HTTP socket."""
    def __init__(self, sock):
        sock.settimeout(20)
        self.stream = sock.makefile("rwb")
        sock.close()

    def send(self, data):
        self.stream.write(json.dumps(data).encode() + b"\n")
        self.stream.flush()

    def recv(self):
        return json.loads(self.stream.readline())


def serve(pipe):
    with patch.dict(sys.modules, ros_modules()):
        import main as perception
        logging.disable(logging.INFO)
        graph = SimGraph()
        plugins = {NAME: {"enabled": True}, "audio_mixer": {"enabled": False},
                   "echo_cancellation": {"enabled": False}}
        bundle = perception._bundle = perception.PerceptionBundle({"plugins": plugins}, graph)
        calls = []
        dispatch = bundle.dispatch

        def track(name, args):
            calls.append((args["action"], args.get("instance_id")))
            return dispatch(name, args)

        bundle.dispatch = track
        with perception.ThreadingHTTPServer(("127.0.0.1", 0), perception.make_handler()) as server:
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            pipe.send((server.server_port, bundle.get_all_tools()))
            try:
                while pipe.recv() == "replay":
                    graph.replay()
                    pipe.send((calls, [n.outputs[-1] for n in graph.nodes]))
            finally:
                server.shutdown()
                worker.join()
                bundle.shutdown()


class SimulatedReplayTest(unittest.TestCase):
    def test_subscription_budget_and_isolation(self):
        for depth in (False, True):
            with self.subTest(depth=depth), patch.dict(sys.modules, ros_modules()):
                graph = SimGraph()
                plugin = CrossViewObjectConsistencyPlugin({}, graph)
                for edge in PAIRS:
                    cfg = pair_config(edge, depth)
                    result = plugin.dispatch(NAME, dict(action="start", instance_id=edge,
                                                        rig_json=json.dumps(cfg), input_topics=wire(cfg)))
                    self.assertEqual(result["state"], "running", result)
                count = sum(len(n.subscriptions) for n in graph.nodes)
                self.assertEqual(count, 18 if depth else 12)
                self.assertEqual(len(graph.nodes), 3)
                times = [graph.replay() for _ in range(8)]
                buffered = sum(d.nbytes for i in plugin._instances.values()
                               for side in i.sync.buffers for d in side["depth"].values())
                self.assertEqual(buffered, 6 * 8 * 480 * 640 * 4 if depth else 0)
                try:
                    import psutil
                    rss = psutil.Process().memory_info().rss
                except ImportError:
                    rss = None
                stopped = graph.nodes[0]
                plugin.dispatch(NAME, dict(action="stop", instance_id="ab"))
                graph.replay()
                self.assertFalse(stopped.subscriptions)
                self.assertEqual(len(stopped.outputs), 8)
                self.assertEqual(len(graph.nodes), 2)
                self.assertEqual(len(graph.sources), 3)
                self.assertEqual(len(graph.vops), 3)
                self.assertEqual([s.sequence for s in graph.sources.values()], [9]*3)
                self.assertEqual([v.calls for v in graph.vops.values()], [9]*3)
                for node in graph.nodes:
                    self.assertEqual(node.outputs[-1]["capture_frames"][0]["frame_sequence"], 9)
                print(json.dumps(dict(simulated_capture=3, simulated_vop=3, pair_subscriptions=count,
                                      depth_buffer_bytes=buffered, rss_bytes=rss,
                                      mean_replay_ms=round(sum(times)/len(times), 3), remaining_pairs=2)))
                plugin.stop()
                self.assertFalse(graph.nodes)


def package(name):
    module = ModuleType(name)
    module.__path__ = [str(CORE / name)]
    return module


@unittest.skipUnless(all(importlib.util.find_spec(m) for m in
                         ("fastapi", "openai", "aiohttp", "jsonschema", "yaml")),
                     "requires Agent Core Python dependencies and PyYAML")
class CoreTest(unittest.TestCase):
    def test_core_http(self):
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen()
            listener.settimeout(20)
            process = subprocess.Popen([sys.executable, "-B", "-X", "utf8", __file__,
                                        "--serve", str(listener.getsockname()[1])])
            self.addCleanup(self.reap, process)
            pipe = Control(listener.accept()[0])
        try:
            port, tools = pipe.recv()
            url = f"http://127.0.0.1:{port}/mcp"
            store = {"services": {"mcp": [dict(id="sim", url=url, tools=tools)]}}
            isolated = {"config": SimpleNamespace(main=store), "event": package("event"),
                        "api": package("api"), "event_bus": Mock(),
                        "api.motus_stream": SimpleNamespace(push_event=AsyncMock()),
                        "api.inspection": SimpleNamespace(register_topic_internal=AsyncMock()),
                        "channel.manager": SimpleNamespace(manager=Mock(), _get_channel_configs=list)}
            isolated.update({name: Mock() for name in ("log", "client", "collector", "perf_log", "prompt")})
            with patch.dict(sys.modules, isolated), patch.object(sys, "path", [str(CORE), *sys.path]):
                with asyncio.Runner(loop_factory=asyncio.SelectorEventLoop) as runner:
                    runner.run(self.run_core(pipe, url, store))
        finally:
            pipe.send("stop")
            pipe.stream.close()
        self.assertEqual(process.wait(10), 0)

    @staticmethod
    def reap(process):
        if process.poll() is None:
            process.terminate()
            process.wait(10)

    async def run_core(self, pipe, url, store):
        from api import skills, config as canvas, mcp_manage, solutions, canvas as layout
        from event import llm, skills as runtime
        import mcp_client

        skill = json.loads((ROOT / "perception/skills/cross_view_three_pair_check.json").read_text("utf8"))
        self.assertEqual(skills.validate_local_skill(skill), skill)
        self.assertEqual((await skills.import_local_skill(skill))["code"], 200)
        await runtime.Tools().activate_skill(skill["slug"])
        self.assertEqual(runtime.get_active_skills()[0]["instruction"], skill["instruction"])
        with patch.object(mcp_client, "_start_sse"):
            await mcp_client._connect_one("sim", "simulated", url, "")
        visible = mcp_client.all_schemas()
        name = f"mcp__sim__{NAME}__snapshot"
        self.assertEqual([s["name"] for s in visible], [name])
        self.assertTrue(mcp_client.registry["sim"]["tool_meta"][name]["read_only"])
        self.assertTrue({"mode", "group_id", "expected_pairs", "target_instance_id"}
                        <= visible[0]["parameters"]["properties"].keys())

        cards = [dict(id="core", deviceRef="core", toolName="decision_core"),
                 dict(id="sink", deviceRef="fixture", toolName="inspection")]
        connections, configs = [], {}
        for camera in "abc":
            for role in ("rgb", "objects"):
                topic = f"/{camera}/{role}"
                cards.append(dict(id=topic, deviceRef="fixture", toolName=role,
                                  topicOut=[dict(topic=topic)]))
            connections.append(dict(fromCardId=f"/{camera}/rgb", toCardId=f"/{camera}/objects"))
        for edge in PAIRS:
            cfg = pair_config(edge)
            # Old saved outputs are intentionally stale. Live info must win.
            cards.append(dict(id=edge, deviceRef="pair", toolName=NAME, topicOut=[dict(topic="/old")]))
            configs[f"pair:{NAME}:{edge}"] = dict(rig_json=json.dumps(cfg))
            for topic in wire(cfg):
                connections.append(dict(fromCardId=topic, toCardId=edge, fromTopic=topic))
        connections.append(dict(fromCardId="ab", toCardId="sink", fromTopic="/old"))
        legacy = dict(cards=cards, connections=connections, toolConfigs=configs,
                      execConnections=[dict(fromCardId="core", toToolName=NAME, toCardId="ab")])
        # Only the in-memory store is used. Suppress DB cleanup and eager background
        # config forwarding. The real start path replays each saved row over HTTP.
        with patch.object(layout, "delete_all_tool_configs", return_value=0), patch.object(
                layout, "apply_tool_config"):
            imported = await solutions._apply_canvas(legacy, dict(pair="sim", fixture="fixture", core="agentcore"))
        self.assertEqual(imported["toolConfigsWritten"], 3)
        calls = []
        real_call = mcp_manage.mcp_call_tool

        async def route(mid, req, **kwargs):
            if mid in ("fixture", "agentcore"):
                if req.tool == "inspection":
                    calls.append(req.arguments)
                return dict(code=200, data=dict(state="running"))
            return await real_call(mid, req, **kwargs)

        with patch.object(mcp_manage, "mcp_call_tool", route), patch.object(
                mcp_manage, "_notify_inspector", AsyncMock()), patch.object(
                canvas, "_do_stop_project", AsyncMock()):
            self.assertTrue(await canvas._do_start_project_impl())
        self.assertRegex(calls[0]["input_topic"], r"/cvoc_ab_[0-9a-f]{8}/state$")
        pipe.send("replay")
        history, outputs = pipe.recv()
        self.assertEqual(len(outputs), 3)
        for edge in PAIRS:
            self.assertEqual([a for a, k in history if k == edge], ["config", "start", "info"])
        binding = SimpleNamespace()
        schemas = llm.Event._get_bound_tool_schemas(binding)
        self.assertEqual([s["name"] for s in schemas], [name])
        self.assertEqual(binding._bound_instance_ids[name], "ab")
        result = json.loads(await mcp_client.call_tool(name, dict(
            instance_id=binding._bound_instance_ids[name], mode="all_pairs", group_id="bench",
            expected_pairs=list(map(list, PAIRS)))))
        self.assertEqual(result["round_alignment"]["status"], "synchronized_bounded")
        self.assertEqual(len(result["round_pairs"]), 3)
        self.assertTrue(all(r["reason"] == "missing_calibration" for r in result["round_pairs"]))
        stopped = await mcp_client.call_tool_direct("sim", NAME, dict(action="stop", instance_id="ab"))
        self.assertEqual(stopped["state"], "idle")
        pipe.send("replay")
        history, outputs = pipe.recv()
        self.assertEqual(history[-2:], [["snapshot", "ab"], ["stop", "ab"]])
        self.assertEqual(len(outputs), 2)
        self.assertTrue(all(o["capture_frames"][0]["frame_sequence"] == 2 for o in outputs))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        serve(Control(socket.create_connection(("127.0.0.1", int(sys.argv[2])))))
    else:
        unittest.main()
