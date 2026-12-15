import json
import time
import tracemalloc
import unittest
import uuid
import zlib
from unittest.mock import Mock, patch

import numpy as np

import plugins.cross_view_object_consistency as cvoc
from plugins.cross_view_object_consistency import (
    CrossViewObjectConsistencyPlugin, Synchronizer, decode_depth,
)
from plugins.cross_view_geometry import calibration, compare
from utils.frame_source import capture_identity


def record(camera_id, x, focal):
    return dict(camera_id=camera_id, world_frame="bench", direction="camera_to_world",
                rectified=True, depth_registered=True, size=[640, 480], error_m=.003,
                K=[focal, 0, 320, 0, focal, 240, 0, 0, 1],
                T_world_camera=[1, 0, 0, x, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1])


def scene(points, camera, occluder=None):
    k, pose, _, _, _ = camera
    depth = np.full((480, 640), 2.0, np.float32)
    objects = []
    for point in points:
        xyz = pose[:3, :3].T @ (np.asarray(point) - pose[:3, 3])
        u, v = (k @ xyz)[:2] / xyz[2]
        if 8 <= u < 632 and 8 <= v < 472:
            objects.append(dict(name="block", confidence=.95, bbox=[u-5, v-5, u+5, v+5]))
            depth[int(v)-5:int(v)+6, int(u)-5:int(u)+6] = xyz[2]
    if occluder is not None:
        u, v, extent = occluder
        depth[v-extent:v+extent, u-extent:u+extent] = .7
    return objects, depth


def rig():
    return dict(camera_ids=["a", "b"], session_id="test",
                calibration={"a": record("a", 0, 420), "b": record("b", .2, 510)})


class GeometryTest(unittest.TestCase):
    def setUp(self):
        self.records = rig()["calibration"]
        self.cameras = [calibration(self.records[i], i) for i in "ab"]

    def run_scene(self, a, b, occluder=None):
        oa, da = scene(a, self.cameras[0])
        ob, db = scene(b, self.cameras[1], occluder)
        return compare([oa, ob], [da, db], self.cameras, .06, .25, .03, .35)

    def test_different_intrinsics_and_extrinsics(self):
        result = self.run_scene([(0, 0, 1), (.32, 0, 1)], [(.32, 0, 1), (0, 0, 1)])
        self.assertEqual(result["state"], "consistent")
        self.assertEqual([(m["a_id"], m["b_id"]) for m in result["matched_targets"]], [(0, 1), (1, 0)])
        self.assertLess(result["position_residual_m"], 1e-6)

    def test_known_offset(self):
        result = self.run_scene([(0, 0, 1)], [(.12, 0, 1)])
        self.assertEqual(result["state"], "inconsistent")
        self.assertAlmostEqual(result["position_residual_m"], .12)

    def test_close_same_class(self):
        self.assertEqual(self.run_scene([(0, 0, 1), (.025, 0, 1)],
                                       [(0, 0, 1), (.025, 0, 1)])["state"], "ambiguous")

    def test_full_occlusion_and_missed_detection(self):
        for occluder, reason in [(None, "not_detected_in_other_view"),
                                 ((218, 240, 4), "possible_occlusion")]:
            result = self.run_scene([(0, 0, 1)], [], occluder)
            self.assertEqual(result["state"], "insufficient_evidence")
            self.assertEqual(result["unmatched_targets"][0]["reason"], reason)
        result = self.run_scene([(-.57, 0, 1)], [])
        self.assertEqual(result["unmatched_targets"][0]["reason"], "outside_other_view")

    def test_partial_occlusion(self):
        result = self.run_scene([(0, 0, 1)], [(0, 0, 1)], (218, 240, 1))
        self.assertIn("mixed_target_depth", result["unmatched_targets"][-1]["reason"])

    def test_wrong_direction_and_invalid_rotation(self):
        bad = self.records["b"]
        bad["direction"] = "world_to_camera"
        with self.assertRaises(ValueError):
            calibration(bad, "b")
        bad["direction"] = "camera_to_world"
        bad["T_world_camera"][0] = -1
        with self.assertRaises(ValueError):
            calibration(bad, "b")

    def test_wrong_but_rigid_translation_is_detectable_in_fixture(self):
        oa, da = scene([(0, 0, 1)], self.cameras[0])
        ob, db = scene([(0, 0, 1)], self.cameras[1])
        self.records["b"]["T_world_camera"][3] = .33
        bad = calibration(self.records["b"], "b")
        outcome = compare([oa, ob], [da, db], [self.cameras[0], bad], .06, .25, .03, .35)
        self.assertEqual(outcome["state"], "inconsistent")

    def test_rotated_camera(self):
        pose = np.eye(4)
        pose[:3, :3] = [[.8, 0, .6], [0, 1, 0], [-.6, 0, .8]]
        pose[0, 3] = -.4
        self.records["b"]["T_world_camera"] = pose.flatten().tolist()
        self.cameras[1] = calibration(self.records["b"], "b")
        self.assertEqual(self.run_scene([(0, 0, 1)], [(0, 0, 1)])["state"], "consistent")


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.sync = Synchronizer({**rig(), "buffer_size": 2})
        self.sync.start_ns = 1_000_000_000

    def send(self, side, ns, session="test", depth=True):
        source = dict(frame_id=f"{'ab'[side]}@{session}", stamp_ns=ns)
        obj, grid = scene([(0, 0, 1)], self.sync.cameras[side])
        self.sync.ingest(side, "rgb", source, None, ns / 1e9)
        self.sync.ingest(side, "objects", source, dict(objects=obj, source_size=[640, 480]), ns / 1e9)
        if depth:
            self.sync.ingest(side, "depth", source, grid, ns / 1e9)

    def test_join_and_stale(self):
        self.send(0, 1_010_000_000)
        self.send(1, 1_020_000_000)
        result = self.sync.result(1.03)
        self.assertEqual(result["state"], "consistent")
        self.assertEqual(result["time_offset_ms"], 10)
        self.assertEqual(self.sync.result(3)["state"], "stale")

    def test_skew_session_and_missing_depth(self):
        self.send(0, 1_010_000_000)
        self.send(1, 1_020_000_000, session="old")
        self.assertEqual(self.sync.result(1.03)["reason"], "unverified_camera_or_session")
        self.send(1, 1_120_000_000, depth=False)
        self.assertEqual(self.sync.result(1.13)["reason"], "cross_view_time_offset_exceeded")
        self.send(0, 1_120_000_000)
        self.assertEqual(self.sync.result(1.13)["reason"], "camera_b_aligned_depth_unavailable")
        self.sync.cameras = None
        self.assertEqual(self.sync.result(1.13)["reason"], "missing_calibration")

    def test_capacity_duplicates_and_reordering(self):
        for ns in (1_010_000_000, 1_020_000_000, 1_030_000_000, 1_030_000_000, 1_025_000_000):
            self.send(0, ns)
        self.assertEqual(list(self.sync.buffers[0]["rgb"]), [1_020_000_000, 1_030_000_000])

    def test_bounded_decode(self):
        raw = np.full((480, 640), 1234, dtype="<u2").tobytes()
        self.assertAlmostEqual(float(decode_depth(zlib.compress(raw))[0, 0]), 1.234, places=6)
        for invalid in (raw[:-1], raw + b"00", raw * 20):
            with self.assertRaises(ValueError):
                decode_depth(zlib.compress(invalid))

    def test_mcp_config_and_ports(self):
        plugin = CrossViewObjectConsistencyPlugin({}, None)
        tool = plugin.get_tools()[0]
        self.assertEqual(len(tool["topic_in"]), 6)
        self.assertFalse(plugin.dispatch(tool["name"], {"action": "config", "rig_json": "{}"})["adapter_ok"])
        self.assertTrue(plugin.dispatch(tool["name"], {
            "action": "config", "rig_json": json.dumps(rig()),
        })["calibrated"])
        for _ in range(5):
            self.assertEqual(plugin.dispatch(tool["name"], {"action": "stop"})["state"], "idle")


def capture_rig(*, calibrated=True, clock_bound=True):
    config = rig()
    config.pop("session_id")
    config["device_ids"] = ["a" * 32, "b" * 32]
    for side, camera in enumerate("ab"):
        config["calibration"][camera].update(
            device_id=config["device_ids"][side], calibration_version="survey-v1")
    if not calibrated:
        config.pop("calibration")
    if clock_bound:
        config["time_error_ms"] = 5
    return config


def capture_source(side, ns, sequence, generation=1):
    camera = "ab"[side]
    session = f"{side * 100 + generation:032x}"
    tag = f"motus.capture/1|{camera}|{camera}_color_optical_frame|{session}|{sequence}|host_read|{camera * 32}"
    return {"stamp_ns": ns, "frame_id": tag}


class CaptureSourceTest(unittest.TestCase):
    def configure(self, **options):
        self.sync = Synchronizer(capture_rig(**options))
        self.sync.start_ns = self.sync.cutover_ns = 1_000_000_000

    def feed(self, side, ns, seq, generation=1, *, depth=True, source_side=None):
        source = capture_source(side if source_side is None else source_side, ns, seq, generation)
        camera = calibration(rig()["calibration"]["ab"[side]], "ab"[side])
        objects, grid = scene([(0, 0, 1)], camera)
        self.sync.ingest(side, "rgb", source, None, ns / 1e9)
        self.sync.ingest(side, "objects", source, dict(objects=objects, source_size=[640, 480]), ns / 1e9)
        if depth:
            self.sync.ingest(side, "depth", source, grid, ns / 1e9)

    def test_independent_sessions_and_qualified_depth(self):
        self.configure()
        for side in range(2):
            self.feed(side, 1_010_000_000, 1)
        result = self.sync.result(1.02)
        self.assertEqual(result["state"], "consistent")
        self.assertEqual(result["capability_level"], 2)
        self.assertNotEqual(*result["capture_sessions"])
        self.assertEqual([frame["camera_id"] for frame in result["capture_frames"]], ["a", "b"])

    def test_restart_flushes_pair_and_rejects_retired_session(self):
        self.configure()
        for side in range(2):
            self.feed(side, 1_010_000_000, 1)
        self.feed(0, 1_030_000_000, 1, generation=2)
        self.assertNotEqual(self.sync.result(1.03)["state"], "consistent")
        self.feed(0, 1_040_000_000, 2)  # Delayed retired session even with a higher stamp.
        self.feed(1, 1_045_000_000, 2)
        result = self.sync.result(1.05)
        self.assertEqual(result["state"], "consistent")
        self.assertEqual(result["capture_frames"][0]["capture_timestamp_ns"], 1_030_000_000)

    def test_offline_and_wrong_camera_reject_cached_pair_then_recover(self):
        self.configure()
        for side in range(2):
            self.feed(side, 1_010_000_000, 1)
        self.sync.ingest(0, "rgb", {"frame_id": "motus.capture/1|offline",
                                   "frame_valid": False, "stamp_ns": 0}, None, 1.02)
        self.assertEqual(self.sync.result(1.02)["reason"], "invalid_or_offline_capture_frame")
        self.feed(0, 1_025_000_000, 2, source_side=1)
        self.assertEqual(self.sync.result(1.03)["reason"], "capture_camera_or_device_mismatch")
        for side in range(2):
            self.feed(side, 1_035_000_000, 3)
        self.assertEqual(self.sync.result(1.04)["state"], "consistent")

    def test_levels_and_unverified_clock(self):
        self.configure(calibrated=False)
        for side in range(2):
            self.feed(side, 1_010_000_000, 1, depth=False)
        result = self.sync.result(1.02)
        self.assertEqual((result["capability_level"], result["reason"]), (0, "missing_calibration"))
        self.configure()
        for side in range(2):
            self.feed(side, 1_010_000_000, 1, depth=False)
        result = self.sync.result(1.02)
        self.assertEqual((result["capability_level"], result["epipolar_candidate_count"]), (1, 1))
        self.assertIsNone(result["position_residual_m"])
        self.configure(clock_bound=False)
        for side in range(2):
            self.feed(side, 1_010_000_000, 1)
        self.assertEqual(self.sync.result(1.02)["reason"], "capture_clock_error_unverified_or_exceeds_limit")

    def test_stale_b_then_fresh_frames_only(self):
        self.configure()
        for side in range(2):
            self.feed(side, 1_010_000_000, 1)
        self.feed(0, 2_020_000_000, 2)
        self.assertEqual(self.sync.result(2.03)["reason"], "camera_b_rgb_stream_stale")
        self.feed(1, 2_040_000_000, 1, generation=2)
        self.assertNotEqual(self.sync.result(2.04)["state"], "consistent")
        self.feed(0, 2_045_000_000, 3)
        self.assertEqual(self.sync.result(2.05)["state"], "consistent")

    def test_unmatched_calibration_versions_and_invalid_depth(self):
        config = capture_rig()
        config["calibration"]["b"]["calibration_version"] = "stale-survey"
        self.sync = Synchronizer(config)
        self.sync.start_ns = 1_000_000_000
        for side in range(2):
            self.feed(side, 1_010_000_000, 1)
        self.assertEqual(self.sync.result(1.02)["reason"], "invalid_calibration")
        self.configure()
        self.feed(0, 1_010_000_000, 1)
        self.feed(1, 1_010_000_000, 1, depth=False)
        source = capture_source(1, 1_010_000_000, 1)
        self.sync.ingest(1, "depth", source, np.zeros((480, 640), np.float32), 1.01)
        result = self.sync.result(1.02)
        self.assertEqual((result["capability_level"], result["reason"]), (1, "camera_b_depth_invalid"))

    def test_rgb_only_without_detectors_reports_observed_timing(self):
        config = capture_rig(calibrated=False, clock_bound=False)
        config["topics"] = {"a": {"rgb": "/a"}, "b": {"rgb": "/b"}}
        sync = Synchronizer(config)
        sync.start_ns = 1_000_000_000
        for side in range(2):
            stamp = 1_010_000_000 + 5_000_000 * side
            sync.ingest(side, "rgb", capture_source(side, stamp, 1), None, stamp / 1e9)
        result = sync.result(1.02)
        self.assertEqual(result["time_offset_ms"], 5)
        self.assertEqual(result["reason"], "camera_a_objects_not_connected")
        self.assertEqual(result["sync_status"], "unqualified")

    def test_replay_preserves_timing_and_independent_sessions(self):
        from tools.replay_cross_view import rebase_source

        tags = [capture_source(side, 100 + side, 7) for side in range(2)]
        run = uuid.uuid4()
        rebased = [rebase_source(row["frame_id"], row["stamp_ns"], 1000, run) for row in tags]
        self.assertEqual([stamp for _, stamp in rebased], [1100, 1101])
        parsed = [capture_identity(tag) for tag, _ in rebased]
        self.assertNotEqual(parsed[0]["capture_session_id"], parsed[1]["capture_session_id"])
        self.assertEqual(rebased[0], rebase_source(tags[0]["frame_id"], 100, 1000, run))
        self.assertEqual(rebase_source("motus.capture/1|offline", 0, 1000, run),
                         ("motus.capture/1|offline", 0))

    def test_equal_stamp_with_different_frame_sequence_does_not_join(self):
        self.configure()
        self.feed(1, 1_010_000_000, 1)
        self.sync.ingest(0, "rgb", capture_source(0, 1_010_000_000, 1), None, 1.01)
        self.sync.ingest(0, "objects", capture_source(0, 1_010_000_000, 2), {}, 1.01)
        self.assertEqual(self.sync.result(1.02)["reason"], "awaiting_synchronized_frames")


PAIRS = ("ab", "ac", "bc")


def pair_config(edge, depth=False, **options):
    roles = ("rgb", "objects", "depth") if depth else ("rgb", "objects")
    return dict(camera_ids=list(edge), device_ids=[c * 32 for c in edge],
                topics={s: {r: f"/{c}/{r}" for r in roles} for s, c in zip("ab", edge)},
                **{"group_id": "bench", "time_error_ms": 0, **options})


def wire(config):
    return [topic for side in config["topics"].values() for topic in side.values()]


def frame(camera, ns, seq=100, generation=1, optical=None, clock="host_read"):
    optical = optical or f"{camera}_color_optical_frame"
    session = f"{ord(camera)*100+generation:032x}"
    tag = f"motus.capture/1|{camera}|{optical}|{session}|{seq}|{clock}|{camera*32}"
    return dict(stamp_ns=ns, frame_id=tag)


class MultiPairTest(unittest.TestCase):
    def setUp(self):
        self.plugin = CrossViewObjectConsistencyPlugin({}, Mock())
        self.open = self.enterContext(patch.object(self.plugin, "_open", side_effect=lambda *a: Mock()))
        self.clock = self.enterContext(patch.object(cvoc, "time"))
        self.clock.time_ns.return_value = 1_000_000_000
        self.clock.time.return_value = 1.2
        self.addCleanup(self.plugin.stop)

    def call(self, key, action="info", **args):
        return self.plugin.dispatch(cvoc.NAME, dict(instance_id=key, action=action, **args))

    def start(self, key, edge=None, **opts):
        config = pair_config(edge or key, **opts)
        self.assertEqual(self.call(key, "config", rig_json=json.dumps(config))["state"], "configured")
        result = self.call(key, "start", input_topics=wire(config))
        self.assertEqual(result["state"], "running", result)
        return self.plugin._instances[key].sync

    def feed(self, key, camera, ms=10, seq=100, generation=1, roles=("rgb", "objects"), **kw):
        sync = self.plugin._instances[key].sync
        source = frame(camera, 1_000_000_000 + ms * 1_000_000, seq, generation, **kw)
        for role in roles:
            sync.ingest(sync.ids.index(camera), role, source,
                        {"objects": []} if role == "objects" else None, 1.2)

    def trio(self, offsets=(10, 10, 10), **options):
        for edge in PAIRS:
            self.start(edge, **options.get(edge, {}))
            for camera in edge:
                self.feed(edge, camera, offsets["abc".index(camera)])

    def snapshot(self, **args):
        return self.call("ab", "snapshot", mode="all_pairs", **args)

    def check(self, status, **args):
        result = self.snapshot(**args)
        self.assertEqual(result["round_alignment"]["status"], status, result["round_alignment"])
        self.assertEqual(len(result["round_pairs"]), 3 if status.startswith("synchronized_") else 0)
        self.assertFalse(result["three_view_identity_closure"])
        return result

    def test_ports_and_restart(self):
        tool = self.plugin.get_tools()[0]
        self.assertTrue(tool["multiInstance"])
        self.assertNotIn("topic", tool["topic_out"][0])
        self.assertTrue(tool["inputSchema"]["x-action-params"]["snapshot"]["readOnly"])
        ids = ["1/a", "1-a", "1_a"]
        previews = [self.call(i) for i in ids]
        self.assertTrue(all(p["preview"] and len(p["topic_in"]) == 6 for p in previews))
        for i in ids:
            self.start(i, "ab")
        self.assertEqual(len({r.node_name for r in self.plugin._instances.values()}), 3)
        self.assertEqual(len({p["topic_out"][0]["topic"] for p in previews}), 3)
        for key in ids:
            self.assertRegex(self.plugin._instances[key].node_name, "^cvoc_1_a_[0-9a-f]{8}$")
        topics = wire(pair_config("ab"))
        self.assertEqual(self.call(ids[0], "start", input_topics=topics[::-1])["state"], "running")
        self.assertEqual(self.open.call_count, 3)
        self.assertEqual(self.call(ids[0], "start", input_topics=topics[:-1])["state"], "error")
        self.assertFalse(self.call(ids[0], "config", rig_json="{}")["adapter_ok"])
        self.assertEqual(self.call(ids[0], "start", rig_json="{}", input_topics=topics)["state"], "error")
        self.call(ids[0], "stop")
        self.assertEqual(self.call(ids[1])["state"], "running")
        self.start(ids[0], "ab")
        self.assertEqual(self.plugin._instances[ids[0]].generation, 2)
        self.plugin.stop()
        self.assertTrue(all(self.call(i)["state"] == "idle" for i in ids))

    def test_explicit_topic_and_errors(self):
        self.assertEqual(CrossViewObjectConsistencyPlugin({"topic": "/old"}, None).dispatch(
            cvoc.NAME, {})["topic_out"][0]["topic"], "/old")
        self.start("ab", output_topic="/fixed")
        for topic in ("/fixed", "/a/rgb", "/b/objects"):
            cfg = pair_config("ac", output_topic=topic)
            self.call("ac", "config", rig_json=json.dumps(cfg))
            self.assertEqual(self.call("ac")["topic_out"][0]["topic"], topic)
            self.assertEqual(self.call("ac", "start", input_topics=wire(cfg))["state"], "error")
            self.assertEqual(self.call("ac")["state"], "error")
        for opts in (dict(output_topic="/1bad"), dict(group_id="x y"),
                     dict(optical_frame_ids=["a", "a"]), dict(optical_frame_ids=["1x", "b"]),
                     dict(max_time_offset_ms=41)):
            with self.assertRaises(ValueError):
                Synchronizer(pair_config("ab", **opts))

    def test_optics(self):
        sync = self.start("ab", optical_frame_ids=["custom", "other"])
        self.feed("ab", "a")
        self.assertFalse(sync.buffers[0]["rgb"])
        self.feed("ab", "a", ms=20, optical="custom")
        original = frame("a", 1_020_000_000, optical="custom")
        self.assertEqual(sync.headers[0]["rgb"][original["stamp_ns"]], original["frame_id"])

    def test_reopen(self):
        self.trio()
        self.feed("ab", "a", 30, 1, 2)
        result = self.check("session_changed")
        self.assertEqual([d["reason"] for d in result["pairs_latest"]],
                         ["session_changed", "session_changed", "missing_calibration"])
        self.feed("ac", "a", 30, 1, 2)
        self.feed("ac", "a", 40, 101, 1)
        self.feed("ab", "a", 25, 1, 3)
        for edge in ("ab", "ac"):
            self.assertEqual(list(self.plugin._instances[edge].sync.buffers[0]["rgb"]), [1_030_000_000])
        self.assertEqual(self.plugin._shared_sessions["a", "a"*32].epoch, 2)

    def test_fallback_and_frame_mismatch(self):
        self.trio((10, 25, 25))
        self.feed("ab", "a", 20, 101)
        result = self.check("synchronized_bounded")
        self.assertEqual([d["capture_frames"][0]["frame_sequence"] for d in result["pairs_latest"]],
                         [101, 100, 100])
        self.assertTrue(all(d["async_only"] for d in result["pairs_latest"]))
        pair = result["round_pairs"][0]
        self.assertEqual(pair["capture_frames"][0]["frame_sequence"], 100)
        self.assertEqual(pair["freshness_ms"], 190)
        self.assertEqual(pair["camera_ages_ms"], [190, 175])
        self.assertEqual(pair["reason"], "missing_calibration")
        self.plugin._instances["ab"].sync.buffers[0]["objects"].pop(1_010_000_000)
        self.check("shared_camera_frame_mismatch")
        self.feed("ac", "a", 20, 102)
        self.check("shared_camera_frame_mismatch")

    def test_thresholds(self):
        for delta, error, limit, unknown, status in (
                (40, 0, 40, False, "synchronized_bounded"),
                (39, 2, 40, False, "bounded_time_offset_exceeded"),
                (83, 0, 40, False, "global_time_span_exceeded"),
                (25, 0, 20, False, "pair_time_offset_exceeded"),
                (39, 2, 40, True, "bounded_time_offset_exceeded"),
                (39, 1, 40, True, "synchronized_unbounded_clock")):
            with self.subTest(status=status, unknown=unknown):
                self.plugin.stop()
                self.trio((10, 10+delta, 10), ab=dict(time_error_ms=error, max_time_offset_ms=limit),
                          ac=dict(time_error_ms=None if unknown else 0))
                alignment = self.check(status)["round_alignment"]
                self.assertEqual(alignment["global_time_span_ms"], delta)
                self.assertEqual(alignment["clock_error_verified"], status == "synchronized_bounded")

    def test_scope(self):
        self.trio()
        expected = [["b", "a"], ["a", "c"], ["b", "c"]]
        self.start("de", group_id="other")
        self.check("synchronized_bounded", group_id="bench", expected_pairs=expected)
        self.assertEqual(self.call("de", "snapshot", mode="all_pairs", group_id="bench")
                         ["round_alignment"]["status"], "config_mismatch")
        self.check("invalid_expected_pairs", expected_pairs=[expected[0]]*3)
        self.check("ambiguous_group", group_id="other", expected_pairs=expected)
        self.start("duplicate", "ab")
        self.check("ambiguous_group")
        self.assertEqual(self.call("ab", "snapshot", target_instance_id="bc")["camera_a_id"], "b")

    def test_incompatible_sources(self):
        self.trio()
        for field, value in (("device_ids", ["d"*32, "c"*32]),
                             ("optical_frame_ids", ["other", "c_color_optical_frame"]),
                             ("group_id", "other"), ("rgb", "/different"), ("session_id", "legacy")):
            self.call("ac", "stop")
            config = pair_config("ac")
            if field == "rgb":
                config["topics"]["a"]["rgb"] = value
            else:
                config[field] = value
            if field == "session_id":
                config.pop("device_ids")
            self.assertEqual(self.call("ac", "start", input_topics=wire(config),
                                       rig_json=json.dumps(config))["state"], "running")
            self.check("legacy_session_not_eligible" if field == "session_id" else "config_mismatch",
                       expected_pairs=list(map(list, PAIRS)))

    def test_mixed_clocks(self):
        for edge in PAIRS:
            self.start(edge)
            for camera in edge:
                self.feed(edge, camera, clock="hardware" if camera == "a" else "host_read")
        self.check("config_mismatch")
        self.assertEqual(self.call("ab", "snapshot")["sync_status"], "unqualified")

    def test_offline_invalidates_both_subscribers(self):
        self.trio()
        sync = self.plugin._instances["ac"].sync
        sync.ingest(0, "rgb", dict(frame_id="motus.capture/1|offline",
                                   frame_valid=False, stamp_ns=0), None, 1.2)
        result = self.check("invalid_or_offline_capture_frame")
        self.assertEqual([len(r["capture_frames"]) for r in result["pairs_latest"]], [0, 0, 2])

    def test_no_implicit_selection_with_four_instances(self):
        self.trio()
        self.start("de", group_id="extra")
        result = self.plugin.dispatch(cvoc.NAME, dict(action="snapshot", mode="all_pairs"))
        self.assertEqual(result["round_alignment"]["status"], "ambiguous_group")
        self.assertFalse(result["round_pairs"])
        self.check("synchronized_bounded")

    def test_missing_objects_then_stale(self):
        for edge in PAIRS:
            self.start(edge)
            for camera in edge:
                self.feed(edge, camera, roles=("rgb",) if camera == "a" else ("rgb", "objects"))
        self.check("missing_objects")
        self.clock.time.return_value = 2.3
        self.check("stale")

    def test_selected_geometry_does_not_replace_runtime_cache(self):
        sync = self.start("ab", depth=True, calibration=capture_rig()["calibration"])
        for i, camera in enumerate("ab"):
            objects, depth = scene([(0, 0, 1)], sync.cameras[i])
            source = frame(camera, 1_010_000_000)
            for role, value in (("rgb", None), ("objects", dict(objects=objects, source_size=[640, 480])),
                                ("depth", depth)):
                sync.ingest(i, role, source, value, 1.2)
        view = sync.snapshot_view(1.2)
        with self.assertRaises(TypeError):
            view.frames[0][1_010_000_000].objects["objects"][0]["name"] = "changed"
        self.assertEqual(cvoc.evaluate_selected_pair(view, 1_010_000_000, 1_010_000_000)["state"],
                         "consistent")
        self.assertIsNone(sync._comparison)
        sync.result(1.2)
        cached = sync._comparison
        sync.recovering = True
        for _ in range(100):
            self.assertEqual(self.call("ab", "snapshot")["state"], "consistent")
        self.assertIs(sync._comparison, cached)
        self.assertTrue(sync.recovering)

    def test_new_session_must_advance_shared_high_water(self):
        self.trio()
        self.feed("ab", "a", 60, 101)
        self.feed("ac", "a", 50, 1, 2)
        self.assertEqual(self.plugin._shared_sessions["a", "a"*32].epoch, 1)
        self.check("synchronized_bounded")

    def test_read_only(self):
        self.trio()
        sync = self.plugin._instances["ab"].sync
        sync.recovering = True
        sync._comparison = ("sentinel", {})
        self.feed("ab", "a", 15, 101)
        self.clock.time.return_value = 2.012
        def fingerprint():
            return repr([(vars(i.sync), i.generation) for i in self.plugin._instances.values()] +
                        [self.plugin._shared_sessions])
        before = fingerprint()
        for _ in range(100):
            self.snapshot()
            self.call("ab", "snapshot")
            self.call("ab")
        self.assertEqual(fingerprint(), before)

    def test_revalidate(self):
        evaluate = cvoc.evaluate_selected_pair
        for event in ("offline", "reopen", "stop", "restart", "timeout", "duplicate", "new_frame"):
            with self.subTest(event=event):
                self.plugin.stop()
                # Each scenario replays the same initial session from scratch.
                self.plugin = CrossViewObjectConsistencyPlugin({}, Mock())
                self.enterContext(patch.object(self.plugin, "_open", side_effect=lambda *a: Mock()))
                self.addCleanup(self.plugin.stop)
                self.clock.time.return_value = 1.2
                self.trio()
                def inject(*args):
                    if hook.call_count == 1:
                        if event == "offline":
                            self.plugin._instances["ab"].sync.ingest(
                                0, "rgb", dict(frame_id="motus.capture/1|offline",
                                               frame_valid=False, stamp_ns=0), None, 1.2)
                        elif event == "reopen":
                            self.feed("ab", "a", 20, 1, 2)
                        elif event in ("stop", "restart"):
                            self.call("ab", "stop")
                            if event == "restart":
                                self.start("ab")
                        elif event == "duplicate":
                            self.start("duplicate", "ab")
                        elif event == "timeout":
                            self.clock.time.return_value = 2.1
                        else:
                            self.feed("ab", "a", 20, 101)
                    return evaluate(*args)
                with patch.object(cvoc, "evaluate_selected_pair", side_effect=inject) as hook:
                    self.check("synchronized_bounded" if event == "new_frame"
                               else "round_invalidated_during_evaluation")

    def test_round_alignment_evidence_fields(self):
        self.trio((0, 10, 15))
        ok = self.check("synchronized_bounded")
        align = ok["round_alignment"]
        self.assertEqual(ok["mode"], "all_pairs")
        self.assertEqual(ok["observed_at"], self.clock.time.return_value)
        self.assertEqual(ok["group_id"], "bench")
        self.assertEqual(set(align["shared_frames"]), {"a", "b", "c"})
        self.assertEqual(align["shared_frames"]["a"]["frame_sequence"], 100)
        self.assertEqual(align["max_bounded_offset_ms"], 15.0)
        self.assertEqual(align["earliest_freshness_ms"], max(align["camera_ages_ms"].values()))
        self.assertEqual(align["invalidated_pairs"], [])
        self.assertEqual(set(align["unaffected_pairs"]), {"ab", "ac", "bc"})

        self.feed("ab", "a", 25, 1, 2)
        reopened = self.check("session_changed")
        ralign = reopened["round_alignment"]
        self.assertEqual(ralign["shared_frames"], {})
        self.assertEqual(set(ralign["invalidated_pairs"]), {"ab", "ac"})
        self.assertEqual(ralign["unaffected_pairs"], ["bc"])

    def test_malformed_source_size_degrades_without_raising(self):
        cal = rig()["calibration"]
        for side, cam in enumerate(("a", "b")):
            cal[cam]["device_id"] = cam * 32
            cal[cam]["calibration_version"] = "v1"
        cfg = pair_config("ab", calibration=cal)
        self.assertEqual(self.call("cal", "start", rig_json=json.dumps(cfg),
                                   input_topics=wire(cfg))["state"], "running")
        sync = self.plugin._instances["cal"].sync
        for seq, bad_size in enumerate((42, True, "640x480", [True, 480], ["640", 480], [640.0, 480.0], [640]), start=10):
            with self.subTest(bad_size=bad_size):
                stamp = 1_000_000_000 + seq * 1_000_000
                self.clock.time.return_value = stamp / 1e9 + 0.05
                for side, cam in enumerate(cfg["camera_ids"]):
                    tag = f"motus.capture/1|{cam}|{cam}_color_optical_frame|{cam*32}|{seq}|host_read|{cfg['device_ids'][side]}"
                    sec, ns = divmod(stamp, 10**9)
                    rgb = Mock(header=Mock(frame_id=tag, stamp=Mock(sec=sec, nanosec=ns)),
                               data=b"\xff\xd8", format="jpeg")
                    obj = Mock(data=json.dumps(dict(
                        source=dict(frame_id=tag, stamp_ns=stamp),
                        source_size=bad_size if side == 0 else [640, 480],
                        objects=[],
                    )))
                    self.plugin._receive(sync, side, "rgb", rgb)
                    self.plugin._receive(sync, side, "objects", obj)
                snap = self.call("cal", "snapshot")
                self.assertEqual(snap["reason"], "camera_a_calibration_size_mismatch")
                info = self.call("cal", "info")
                self.assertEqual(info["diagnostic"]["reason"], "camera_a_calibration_size_mismatch")
                published = []
                pub = Mock(publish=lambda msg: published.append(json.loads(msg.data)))
                self.plugin._publish(sync, pub, lambda: Mock())
                self.assertEqual(published[-1]["reason"], "camera_a_calibration_size_mismatch")

    def test_partial_rgb_recovery_after_reopen_keeps_invalidated_pairs(self):
        self.trio()
        # Reopen camera A and restore RGB on both sides of AB and AC, without Objects yet.
        for edge in ("ab", "ac"):
            sync = self.plugin._instances[edge].sync
            sync.ingest(0, "rgb", frame("a", 1_025_000_000, 1, 2), None, 1.2)
            other = edge[1]
            sync.ingest(1, "rgb", frame(other, 1_025_000_000, 101, 1), None, 1.2)
        res = self.check("session_changed")
        self.assertEqual(set(res["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
        self.assertEqual(res["round_alignment"]["unaffected_pairs"], ["bc"])

    def test_local_expiry_during_eval_preserves_unexpired_peer_diagnostics(self):
        self.start("ab", max_age_ms=250)
        self.start("ac", max_age_ms=1000)
        self.start("bc", max_age_ms=1000)
        for edge in PAIRS:
            for cam in edge:
                self.feed(edge, cam, 0, 100)
        evaluate = cvoc.evaluate_selected_pair

        def advance(*args):
            if hook.call_count == 1:
                self.clock.time.return_value = 1.26  # 260ms > ab 250ms, <= ac/bc 1000ms
            return evaluate(*args)

        with patch.object(cvoc, "evaluate_selected_pair", side_effect=advance) as hook:
            res = self.check("round_invalidated_during_evaluation")
        self.assertEqual(res["round_pairs"], [])
        self.assertEqual(res["round_alignment"]["invalidated_pairs"], ["ab"])
        self.assertEqual(set(res["round_alignment"]["unaffected_pairs"]), {"ac", "bc"})
        by_id = {p["instance_id"]: p for p in res["pairs_latest"]}
        self.assertEqual(by_id["ab"]["reason"], "evidence_invalidated")
        self.assertEqual(by_id["ac"]["reason"], "missing_calibration")
        self.assertEqual(by_id["bc"]["reason"], "missing_calibration")

    def test_malformed_object_name_serializes_cleanly(self):
        cal = rig()["calibration"]
        for cam in ("a", "b"):
            cal[cam]["device_id"] = cam * 32
            cal[cam]["calibration_version"] = "v1"
        cfg = pair_config("ab", calibration=cal, depth=True)
        self.assertEqual(self.call("cal", "start", rig_json=json.dumps(cfg),
                                   input_topics=wire(cfg))["state"], "running")
        sync = self.plugin._instances["cal"].sync
        stamp = 1_010_000_000
        self.clock.time.return_value = 1.2
        depth = zlib.compress(np.full((480, 640), 1000, dtype="<u2").tobytes())
        for side, cam in enumerate(cfg["camera_ids"]):
            tag = f"motus.capture/1|{cam}|{cam}_color_optical_frame|{cam*32}|10|host_read|{cfg['device_ids'][side]}"
            sec, ns = divmod(stamp, 10**9)
            rgb = Mock(header=Mock(frame_id=tag, stamp=Mock(sec=sec, nanosec=ns)),
                       data=b"\xff\xd8", format="jpeg")
            dmsg = Mock(header=Mock(frame_id=tag, stamp=Mock(sec=sec, nanosec=ns)),
                        data=depth, format="16UC1; compressedDepth zlib")
            objs = [{"name": {"nested": [1, 2]}}] if side == 0 else [{"name": "cup", "confidence": 0.9, "bbox": [100, 100, 160, 160]}]
            obj = Mock(data=json.dumps(dict(
                source=dict(frame_id=tag, stamp_ns=stamp),
                source_size=[640, 480],
                objects=objs,
            )))
            self.plugin._receive(sync, side, "rgb", rgb)
            self.plugin._receive(sync, side, "depth", dmsg)
            self.plugin._receive(sync, side, "objects", obj)
        snap = self.call("cal", "snapshot")
        info = self.call("cal", "info")
        published = []
        pub = Mock(publish=lambda msg: published.append(json.loads(msg.data)))
        self.plugin._publish(sync, pub, lambda: Mock())
        for payload in (snap, info, published[-1]):
            encoded = json.dumps(payload, allow_nan=False)
            self.assertIn("invalid_detection_geometry", encoded)
        self.assertEqual(snap["unmatched_targets"][0]["label"], {"nested": [1, 2]})

    def test_reopen_mismatched_and_async_recovery_tracks_invalidated_pairs(self):
        self.trio()
        # Reopen A: deliver mismatched RGB (1025ms, seq 1) and Objects (1026ms, seq 2),
        # plus valid B/C frames -> A has no exact-matched RGB+Objects pair yet.
        for edge in ("ab", "ac"):
            sync = self.plugin._instances[edge].sync
            sync.ingest(0, "rgb", frame("a", 1_025_000_000, 1, 2), None, 1.2)
            sync.ingest(0, "objects", frame("a", 1_026_000_000, 2, 2), {"objects": []}, 1.2)
            other = edge[1]
            self.feed(edge, other, 25, 101)
        mismatched = self.check("session_changed")
        self.assertEqual(set(mismatched["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
        self.assertEqual(mismatched["round_alignment"]["unaffected_pairs"], ["bc"])

        # Async arrival: Objects for seq 3 (1027ms) arrives before RGB for seq 3 -> still invalidated.
        for edge in ("ab", "ac"):
            sync = self.plugin._instances[edge].sync
            sync.ingest(0, "objects", frame("a", 1_027_000_000, 3, 2), {"objects": []}, 1.2)
        still_waiting = self.check("session_changed")
        self.assertEqual(set(still_waiting["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
        self.assertEqual(still_waiting["round_alignment"]["unaffected_pairs"], ["bc"])

        # Matching RGB for seq 3 (1027ms) completes A on both AB and AC -> full recovery.
        for edge in ("ab", "ac"):
            sync = self.plugin._instances[edge].sync
            sync.ingest(0, "rgb", frame("a", 1_027_000_000, 3, 2), None, 1.2)
        for edge, cam in (("bc", "b"), ("bc", "c")):
            self.feed(edge, cam, 25, 101)
        recovered = self.check("synchronized_bounded")
        self.assertEqual(recovered["round_alignment"]["invalidated_pairs"], [])
        self.assertEqual(set(recovered["round_alignment"]["unaffected_pairs"]), {"ab", "ac", "bc"})

    def test_late_frame_rejection_does_not_mark_valid_pair_invalidated(self):
        self.trio((0, 10, 15))
        ab_sync = self.plugin._instances["ab"].sync
        # Inject an out-of-window late Objects frame (< start_ns) into AB.
        ab_sync.ingest(0, "objects", frame("a", 900_000_000, 99, 1), {"objects": []}, 1.2)
        self.assertEqual(ab_sync.rejected[0], "source_timestamp_outside_live_window")
        res = self.check("synchronized_bounded")
        self.assertEqual(len(res["round_pairs"]), 3)
        self.assertEqual(res["round_alignment"]["invalidated_pairs"], [])
        self.assertEqual(set(res["round_alignment"]["unaffected_pairs"]), {"ab", "ac", "bc"})

    def test_local_expiry_without_common_window_invalidates_only_expired_pair(self):
        self.start("ab", max_age_ms=250)
        self.start("ac", max_age_ms=1000)
        self.start("bc", max_age_ms=1000)
        offsets = {"a": 0, "b": 40, "c": 83}
        for edge in PAIRS:
            for cam in edge:
                self.feed(edge, cam, offsets[cam], 100)
        # Advance clock between snapshot start (1.20s) and revalidation (1.26s) while common_window fails.
        self.clock.time.side_effect = [1.2, 1.2, 1.26]
        res = self.check("global_time_span_exceeded")
        self.assertEqual(res["round_pairs"], [])
        self.assertEqual(res["round_alignment"]["invalidated_pairs"], ["ab"])
        self.assertEqual(set(res["round_alignment"]["unaffected_pairs"]), {"ac", "bc"})
        by_id = {p["instance_id"]: p for p in res["pairs_latest"]}
        self.assertEqual(by_id["ab"]["reason"], "evidence_invalidated")
        self.assertEqual(by_id["ac"]["reason"], "cross_view_time_offset_exceeded")
        self.assertEqual(by_id["bc"]["reason"], "cross_view_time_offset_exceeded")

    def test_reopen_plus_objects_gap_keeps_invalidated_pairs(self):
        self.trio()
        # Advance > max_age (1.0s) while A RGB and B/C keep updating, but A Objects stops.
        self.clock.time.return_value = 2.5
        for edge in ("ab", "ac"):
            sync = self.plugin._instances[edge].sync
            sync.ingest(0, "rgb", frame("a", 2_400_000_000, 200, 1), None, 2.5)
            other = edge[1]
            sync.ingest(1, "rgb", frame(other, 2_400_000_000, 200, 1), None, 2.5)
            sync.ingest(1, "objects", frame(other, 2_400_000_000, 200, 1), {"objects": []}, 2.5)
        for cam in ("b", "c"):
            sync = self.plugin._instances["bc"].sync
            idx = sync.ids.index(cam)
            sync.ingest(idx, "rgb", frame(cam, 2_400_000_000, 200, 1), None, 2.5)
            sync.ingest(idx, "objects", frame(cam, 2_400_000_000, 200, 1), {"objects": []}, 2.5)

        # Now reopen A (generation=2) at 2.45s RGB only -> AB and AC become session_changed.
        self.plugin._instances["ab"].sync.ingest(0, "rgb", frame("a", 2_450_000_000, 1, 2), None, 2.5)
        self.plugin._instances["ac"].sync.ingest(0, "rgb", frame("a", 2_450_000_000, 1, 2), None, 2.5)
        reopened = self.check("session_changed")
        self.assertEqual(set(reopened["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
        self.assertEqual(reopened["round_alignment"]["unaffected_pairs"], ["bc"])

        # Deliver new-session A Objects at 2.46s (mismatched with 2.45s RGB, AND > max_age gap since A's last Objects at 1.2s).
        # The objects-gap _invalidate must NOT wipe session_changed before exact-matched recovery!
        for edge in ("ab", "ac"):
            sync = self.plugin._instances[edge].sync
            sync.ingest(0, "objects", frame("a", 2_460_000_000, 2, 2), {"objects": []}, 2.5)
            other = edge[1]
            sync.ingest(1, "rgb", frame(other, 2_460_000_000, 201, 1), None, 2.5)
            sync.ingest(1, "objects", frame(other, 2_460_000_000, 201, 1), {"objects": []}, 2.5)
        for cam in ("b", "c"):
            sync = self.plugin._instances["bc"].sync
            idx = sync.ids.index(cam)
            sync.ingest(idx, "rgb", frame(cam, 2_460_000_000, 201, 1), None, 2.5)
            sync.ingest(idx, "objects", frame(cam, 2_460_000_000, 201, 1), {"objects": []}, 2.5)
        after_gap = self.check("session_changed")
        self.assertEqual(set(after_gap["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
        self.assertEqual(after_gap["round_alignment"]["unaffected_pairs"], ["bc"])

    def test_legacy_single_pair_snapshot_revalidates_expiry(self):
        cfg = dict(
            camera_ids=["a", "b"],
            session_id="legacy_s1",
            max_age_ms=250,
            topics={
                "a": {"rgb": "/legacy/a/rgb", "objects": "/legacy/a/objects"},
                "b": {"rgb": "/legacy/b/rgb", "objects": "/legacy/b/objects"},
            },
        )
        self.assertEqual(self.call("leg", "start", rig_json=json.dumps(cfg),
                                   input_topics=wire(cfg))["state"], "running")
        sync = self.plugin._instances["leg"].sync
        for side, cam in enumerate(("a", "b")):
            src = dict(frame_id=f"{cam}@legacy_s1", stamp_ns=1_000_000_000)
            sync.ingest(side, "rgb", src, None, 1.2)
            sync.ingest(side, "objects", src, {"objects": []}, 1.2)
        # First time.time() at snapshot start is 1.20s (age 200ms <= 250ms); revalidation at 1.26s (260ms > 250ms).
        self.clock.time.side_effect = [1.2, 1.26]
        res = self.call("leg", "snapshot")
        self.assertEqual(res["state"], "error")
        self.assertEqual(res["error"], "snapshot_invalidated")
        self.assertFalse(res["three_view_identity_closure"])

    def test_same_timestamp_wrong_source_rgb_invalidates_and_duplicate_rgb_preserves(self):
        stamp = 1_010_000_000
        sec, ns = divmod(stamp, 10**9)
        cases = (
            ("wrong_camera", frame("c", stamp, 100)["frame_id"], True),
            ("wrong_device", f"motus.capture/1|a|a_color_optical_frame|{ord('a')*100+1:032x}|100|host_read|{'f'*32}", True),
            ("wrong_optical", frame("a", stamp, 100, optical="wrong_optical_frame")["frame_id"], True),
            ("clock_change", frame("a", stamp, 100, clock="hardware")["frame_id"], True),
            ("valid_duplicate", frame("a", stamp, 100)["frame_id"], False),
        )
        for label, tag, should_invalidate in cases:
            with self.subTest(case=label):
                self.plugin.stop()
                self.plugin._shared_sessions.clear()
                self.trio((10, 10, 10))
                ab_sync = self.plugin._instances["ab"].sync
                evaluate = cvoc.evaluate_selected_pair

                def inject(*args):
                    if hook.call_count == 1:
                        msg = Mock(header=Mock(frame_id=tag, stamp=Mock(sec=sec, nanosec=ns)),
                                   data=b"\xff\xd8", format="jpeg")
                        self.plugin._receive(ab_sync, 0, "rgb", msg)
                    return evaluate(*args)

                with patch.object(cvoc, "evaluate_selected_pair", side_effect=inject) as hook:
                    res = self.check("round_invalidated_during_evaluation" if should_invalidate
                                     else "synchronized_bounded")
                if should_invalidate:
                    self.assertEqual(res["round_pairs"], [])
                    self.assertFalse(res["round_alignment"]["clock_error_verified"])
                    self.assertEqual(set(res["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
                    self.assertEqual(res["round_alignment"]["unaffected_pairs"], ["bc"])
                else:
                    self.assertEqual(len(res["round_pairs"]), 3)
                    self.assertTrue(res["round_alignment"]["clock_error_verified"])
                    self.assertEqual(res["round_alignment"]["invalidated_pairs"], [])
                    self.assertEqual(set(res["round_alignment"]["unaffected_pairs"]), {"ab", "ac", "bc"})

    def test_cross_instance_session_reuse_does_not_pollute_shared_table_or_third_pair(self):
        c_session = f"{ord('c') * 100 + 1:032x}"
        a_session = f"{ord('a') * 100 + 1:032x}"
        for entry_edge in ("ab", "ac"):
            for stamp_ns in (1_010_000_000, 1_020_000_000):
                with self.subTest(entry=entry_edge, stamp_ns=stamp_ns):
                    self.plugin.stop()
                    self.plugin._shared_sessions.clear()
                    self.trio((10, 10, 10))
                    a_key = ("a", "a" * 32)
                    before_shared = self.plugin._shared_sessions[a_key]
                    before_state = (before_shared.session_id, list(before_shared.retired),
                                    before_shared.rgb_high_ns, before_shared.epoch)

                    # Inject an A RGB frame reusing C's active session ID into entry_edge.
                    bad_tag = f"motus.capture/1|a|a_color_optical_frame|{c_session}|101|host_read|{'a'*32}"
                    self.plugin._instances[entry_edge].sync.ingest(
                        0, "rgb", dict(stamp_ns=stamp_ns, frame_id=bad_tag), None, 1.2)

                    # Shared table for A must remain completely untouched.
                    after_shared = self.plugin._shared_sessions[a_key]
                    self.assertEqual(
                        (after_shared.session_id, list(after_shared.retired),
                         after_shared.rgb_high_ns, after_shared.epoch),
                        before_state,
                    )

                    # Subsequent valid C frames on AC and BC must NOT invalidate BC.
                    self.feed("ac", "c", 25, 101)
                    self.feed("bc", "c", 25, 101)
                    self.feed("bc", "b", 25, 101)
                    res = self.check("capture_session_reused_between_cameras")
                    self.assertEqual(set(res["round_alignment"]["invalidated_pairs"]), {"ab", "ac"})
                    self.assertEqual(res["round_alignment"]["unaffected_pairs"], ["bc"])
                    by_id = {p["instance_id"]: p for p in res["pairs_latest"]}
                    self.assertEqual(by_id["bc"]["reason"], "missing_calibration")

                    # Original legitimate A session can recover AB and AC cleanly.
                    for edge in ("ab", "ac"):
                        self.feed(edge, "a", 25, 101)
                    self.feed("ab", "b", 25, 101)
                    recovered = self.check("synchronized_bounded")
                    self.assertEqual(recovered["round_alignment"]["invalidated_pairs"], [])
                    self.assertEqual(set(recovered["round_alignment"]["unaffected_pairs"]), {"ab", "ac", "bc"})
                    self.assertEqual(self.plugin._shared_sessions[a_key].session_id, a_session)

    def test_decimal_millisecond_boundary_exact_and_plus_one_ns(self):
        # IEEE 754 float: 32.1 + 0.2 == 32.300000000000004 > 32.3; integer ns must accept <= and reject +1ns.
        for extra_ns, expect_ok in ((0, True), (1, False)):
            with self.subTest(extra_ns=extra_ns):
                self.plugin.stop()
                self.plugin._shared_sessions.clear()
                self.start("ab", max_time_offset_ms=32.3, time_error_ms=0.2)
                self.start("ac", max_time_offset_ms=40, time_error_ms=0)
                self.start("bc", max_time_offset_ms=40, time_error_ms=0)
                stamps = {"a": 1_000_000_000, "b": 1_032_100_000 + extra_ns, "c": 1_016_000_000}
                for edge in PAIRS:
                    sync = self.plugin._instances[edge].sync
                    for cam in edge:
                        src = frame(cam, stamps[cam], 100)
                        idx = sync.ids.index(cam)
                        sync.ingest(idx, "rgb", src, None, 1.2)
                        sync.ingest(idx, "objects", src, {"objects": []}, 1.2)
                pair_snap = self.call("ab", "snapshot")
                all_snap = self.check("synchronized_bounded" if expect_ok else "bounded_time_offset_exceeded")
                if expect_ok:
                    self.assertEqual(pair_snap["sync_status"], "bounded")
                    self.assertTrue(all_snap["round_alignment"]["clock_error_verified"])
                    self.assertEqual(all_snap["round_alignment"]["max_bounded_offset_ms"], 32.3)
                else:
                    self.assertEqual(pair_snap["sync_status"], "unqualified")
                    self.assertFalse(all_snap["round_alignment"]["clock_error_verified"])
                    self.assertEqual(all_snap["round_pairs"], [])


def benchmark(count=500):
    cameras = [calibration(rig()["calibration"][i], i) for i in "ab"]
    rng = np.random.default_rng(713)
    timings, residuals = [], []
    correct = incorrect = 0
    tracemalloc.start()
    for _ in range(count):
        a = [(x, float(rng.uniform(-.1, .1)), 1.) for x in (-.12, .15, .42)]
        b = [a[i] for i in (2, 0, 1)]
        oa, da = scene(a, cameras[0])
        ob, db = scene(b, cameras[1])
        before = time.perf_counter_ns()
        result = compare([oa, ob], [da, db], cameras, .06, .25, .03, .35)
        timings.append((time.perf_counter_ns() - before) / 1e6)
        for item in result["matched_targets"]:
            correct += (2, 0, 1)[item["b_id"]] == item["a_id"]
            incorrect += (2, 0, 1)[item["b_id"]] != item["a_id"]
            residuals.append(item["position_residual_m"])
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(json.dumps(dict(expected=count * 3, correct=correct, incorrect=incorrect,
                          max_residual_m=max(residuals), median_ms=float(np.median(timings)),
                          p95_ms=float(np.percentile(timings, 95)), traced_peak_bytes=peak)))


if __name__ == "__main__":
    import sys

    if "--benchmark" in sys.argv:
        benchmark()
    else:
        unittest.main()
