"""Read-only live RGB/VOP contract check for PR426; no robot lifecycle calls.

Run with PYTHONPATH=perception after sourcing the site's ROS environment.
Only observed motus.capture/1 identities can produce a candidate rig.
"""
import argparse
from collections import Counter, OrderedDict
from itertools import product
import json
import math
import time

from utils.frame_source import capture_identity, source_header


class Audit:
    def __init__(self, topics, max_age_ms):
        self.sides = "abc" if any(k.startswith("c_") for k in topics) else "ab"
        required = {s+"_"+r for s in self.sides for r in ("rgb", "objects")}
        if set(topics) != required or len(set(topics.values())) != len(required):
            raise ValueError("two or three distinct RGB/Objects topic pairs required")
        if not math.isfinite(max_age_ms) or not 0 < max_age_ms <= 10000:
            raise ValueError("max_age_ms must be in (0, 10000]")
        self.topics, self.age = topics, max_age_ms
        self.errors = Counter()
        self.frames = {key: OrderedDict() for key in topics}
        self.identities = {}
        self.retired = {side: set() for side in self.sides}
        self.progress = {}
        self.matched = {side: set() for side in self.sides}

    def invalidate(self, key, reason):
        self.errors[key + ":" + reason] += 1
        side = key.split("_")[0]
        self.frames[side + "_rgb"].clear()
        self.frames[side + "_objects"].clear()
        self.matched[side].clear()

    def observe(self, key, source, now_ns):
        side, role = key.split("_")
        tag = source.get("frame_id") if isinstance(source, dict) else None
        identity = capture_identity(tag)
        stamp = source.get("stamp_ns") if isinstance(source, dict) else None
        if (not identity or not identity["frame_valid"] or type(stamp) is not int
                or stamp <= 0):
            self.invalidate(key, "invalid_source")
            return
        # Never trust redundant JSON fields which disagree with the source tag.
        if any(name in source and source[name] != value for name, value in identity.items()):
            self.invalidate(key, "source_conflict")
            return
        if not 0 <= (now_ns - stamp) / 1e6 <= self.age:
            self.invalidate(key, "stale_or_future")
            return
        session = identity["capture_session_id"]
        if session in self.retired[side]:
            self.errors[key + ":retired_session"] += 1
            return
        binding = (identity["camera_id"], identity["device_id"], identity["optical_frame_id"],
                   identity["timestamp_source"])
        current = self.identities.get(side)
        if current and binding != current[0]:
            self.invalidate(key, "binding_changed")
            return
        if current and session != current[1]:
            # Only RGB can establish a new acquisition session.
            if role != "rgb" or stamp <= current[2]:
                self.errors[key + ":unconfirmed_session"] += 1
                return
            self.retired[side].add(current[1])
            self.frames[side + "_rgb"].clear()
            self.frames[side + "_objects"].clear()
            self.matched[side].clear()
            for name in (side + "_rgb", side + "_objects"):
                self.progress.pop(name, None)
        if not current and role != "rgb":
            self.errors[key + ":awaiting_rgb"] += 1
            return
        sequence = identity["frame_sequence"]
        previous = self.progress.get(key)
        if previous and (sequence <= previous[0] or stamp <= previous[1]):
            self.errors[key + ":duplicate_or_reordered"] += 1
            return
        if role == "rgb":
            self.identities[side] = (binding, session, stamp)
        other = side + ("_objects" if role == "rgb" else "_rgb")
        # A relay must preserve the acquisition stamp along with the tag.
        # Contradictory evidence revokes earlier matches immediately.
        if any(tag == other_tag and stamp != other_stamp
               for other_tag, other_stamp in self.frames[other]):
            self.invalidate(key, "capture_stamp_conflict")
            return
        self.progress[key] = (sequence, stamp)
        token = (tag, stamp)
        self.frames[key][token] = now_ns
        if len(self.frames[key]) > 128:
            self.frames[key].popitem(last=False)
        other = side + ("_objects" if role == "rgb" else "_rgb")
        if token in self.frames[other]:
            self.matched[side].add(token)
            if len(self.matched[side]) > 128:
                self.matched[side].remove(min(self.matched[side], key=lambda item: item[1]))

    def report(self, now_ns, max_offset_ms):
        fresh = {side: [token for token in self.matched[side]
                       if 0 <= (now_ns - token[1]) / 1e6 <= self.age] for side in self.sides}
        bindings = [self.identities.get(side) for side in self.sides]
        distinct = (all(bindings) and len({b[0][0] for b in bindings}) == len(bindings)
                    and len({b[0][1] for b in bindings}) == len(bindings))
        skew = min(((max(t[1] for t in group)-min(t[1] for t in group))/1e6
                    for group in product(*(fresh[s] for s in self.sides))), default=None)
        ready = bool(distinct and skew is not None and skew <= max_offset_ms)
        result = dict(ready=ready, errors=dict(self.errors),
                      current_rgb_vop_matches={s: len(fresh[s]) for s in self.sides},
                      nearest_host_timestamp_offset_ms=skew,
                      exposure_sync_verified=False, calibration_verified=False)
        if ready:
            result["rig_candidate"] = dict(
                camera_ids=[binding[0][0] for binding in bindings],
                device_ids=[binding[0][1] for binding in bindings],
                optical_frame_ids=[binding[0][2] for binding in bindings],
                topics={s: {r: self.topics[s + "_" + r] for r in ("rgb", "objects")} for s in self.sides},
                max_age_ms=self.age, max_time_offset_ms=max_offset_ms)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("a_rgb", "a_objects", "b_rgb", "b_objects"):
        parser.add_argument("--" + key.replace("_", "-"), required=True)
    for key in ("c_rgb", "c_objects"):
        parser.add_argument("--" + key.replace("_", "-"))
    parser.add_argument("--seconds", type=float, default=15)
    parser.add_argument("--max-age-ms", type=float, required=True)
    parser.add_argument("--max-offset-ms", type=float, required=True,
                        help="Diagnostic budget only; does not establish exposure synchronization")
    args = parser.parse_args()
    if not math.isfinite(args.seconds) or not 0 < args.seconds <= 300:
        parser.error("seconds must be in (0, 300]")
    if not math.isfinite(args.max_offset_ms) or not 0 < args.max_offset_ms < args.max_age_ms:
        parser.error("require 0 < max-offset-ms < max-age-ms")
    topics = {key: getattr(args, key) for key in ("a_rgb", "a_objects", "b_rgb", "b_objects")}
    if bool(args.c_rgb) != bool(args.c_objects):
        parser.error("both --c-rgb and --c-objects required for three views")
    if args.c_rgb:
        topics.update(c_rgb=args.c_rgb, c_objects=args.c_objects)
    audit = Audit(topics, args.max_age_ms)
    import rclpy
    from rclpy.node import Node
    from rclpy.qos import qos_profile_sensor_data
    from sensor_msgs.msg import CompressedImage
    from std_msgs.msg import String
    rclpy.init()
    node = Node("cross_view_capture_preflight")

    def receive(key, message):
        try:
            if key.endswith("rgb"):
                data = message.data
                if (not 4 <= len(data) <= 4 * 1024 * 1024
                        or bytes(data[:2]) != b"\xff\xd8" or bytes(data[-2:]) != b"\xff\xd9"):
                    audit.invalidate(key, "invalid_jpeg_envelope")
                    return
            source = (source_header(message.header) if key.endswith("rgb")
                      else json.loads(message.data)["source"])
            audit.observe(key, source, time.time_ns())
        except (ValueError, KeyError, TypeError, AttributeError):
            audit.invalidate(key, "malformed_message")

    for key, topic in topics.items():
        node.create_subscription(CompressedImage if key.endswith("rgb") else String,
                                 topic, lambda m, key=key: receive(key, m), qos_profile_sensor_data)
    try:
        deadline = time.monotonic() + args.seconds
        while time.monotonic() < deadline:
            rclpy.spin_once(node, timeout_sec=.1)
        result = audit.report(time.time_ns(), args.max_offset_ms)
        result["publishers"] = {key: node.count_publishers(topic) for key, topic in topics.items()}
        if any(count != 1 for count in result["publishers"].values()):
            result["ready"] = False
            result.pop("rig_candidate", None)
        print(json.dumps(result, indent=2))
        return 0 if result["ready"] else 1
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
