"""Read-only dual RGB/depth and VOP consistency processor."""
from __future__ import annotations

from collections import OrderedDict, deque
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from itertools import product
from types import MappingProxyType
import hashlib
import json
import math
import re
import threading
import time
import zlib

import numpy as np

from plugins.cross_view_geometry import calibration, compare, epipolar_candidates
from utils.frame_source import capture_identity, source_header
from utils.ros_lifecycle import dispose_node

NAME = "cross_view_object_consistency"
FORMATS = {"rgb": "image/jpeg", "objects": "data/json", "depth": "image/depth-zlib"}


def decode_depth(data):
    size = 640 * 480 * 2
    if len(data) > size + 4096:
        raise ValueError("oversized_depth")
    decoder = zlib.decompressobj()
    raw = decoder.decompress(bytes(data), size + 1)
    if len(raw) != size or not decoder.eof or decoder.unused_data:
        raise ValueError("invalid_depth")
    result = np.frombuffer(raw, dtype="<u2").reshape(480, 640).astype(np.float32)
    result[result == 0] = np.nan
    return result / 1000


def ms_to_ns(value, *, ceil=False):
    """Convert finite milliseconds to integer nanoseconds using decimal rounding."""
    scaled = Decimal(str(float(value))) * 1_000_000
    return int(scaled.to_integral_value(rounding=ROUND_CEILING if ceil else ROUND_FLOOR))


def freeze(value):
    """Freeze JSON once at ingest, so readers can retain payloads across eviction."""
    if isinstance(value, dict):
        return MappingProxyType({k: freeze(v) for k, v in value.items()})
    if isinstance(value, list):
        return tuple(map(freeze, value))
    return value


def thaw(value):
    """Convert frozen or non-JSON-safe values back to plain JSON-serializable structures."""
    if isinstance(value, (MappingProxyType, dict)):
        return {str(k): thaw(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [thaw(v) for v in value]
    if value is None or isinstance(value, (str, int, bool)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        scalar = float(value)
        return scalar if math.isfinite(scalar) else None
    return str(value)


class Synchronizer:
    def __init__(self, config):
        self.share_capture = None
        self.share_failure = None
        self.check_shared_session = None
        self.invalidation_epoch = 0
        self.session_changed = False
        self.failure_invalidated = False
        self.session = config.get("session_id")
        self.device_ids = config.get("device_ids")
        self.live_capture = self.device_ids is not None
        if self.live_capture and (not isinstance(self.device_ids, list)
                or len(self.device_ids) != 2
                or any(not isinstance(d, str) or not re.fullmatch(r"[0-9a-f]{32}", d)
                       for d in self.device_ids)
                or self.device_ids[0] == self.device_ids[1] or self.session is not None):
            raise ValueError("two distinct device_ids required in capture-provenance mode")
        if not isinstance(config.get("camera_ids"), (list, tuple)):
            raise ValueError("camera_ids must be a pair")
        self.ids = tuple(config["camera_ids"])
        if ((not self.live_capture and
             (not isinstance(self.session, str) or not self.session or "@" in self.session))
                or len(self.ids) != 2 or self.ids[0] == self.ids[1]
                or any(not isinstance(i, str) or not i or "@" in i for i in self.ids)):
            raise ValueError("distinct camera_ids and capture session_id required")
        if self.live_capture and any(not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,47}", i) for i in self.ids):
            raise ValueError("invalid capture camera_ids")
        self.optical = config.get("optical_frame_ids", [f"{i}_color_optical_frame" for i in self.ids])
        if ("optical_frame_ids" in config or self.live_capture) and (
                not isinstance(self.optical, list) or len(self.optical) != 2
                or any(not isinstance(f, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,79}", f)
                       for f in self.optical) or self.optical[0] == self.optical[1]):
            raise ValueError("invalid optical_frame_ids")
        if "group_id" in config and not valid_group(config["group_id"]):
            raise ValueError("invalid group_id")
        if "output_topic" in config:
            validate_topic(config["output_topic"])
        self.capacity = config.get("buffer_size", 8)
        raw_skew_ms = float(config.get("max_time_offset_ms", 40))
        self.skew = raw_skew_ms / 1000
        if self.live_capture and (not math.isfinite(raw_skew_ms) or raw_skew_ms > 40):
            raise ValueError("live max_time_offset_ms must not exceed 40")
        self.age = float(config.get("max_age_ms", 1000)) / 1000
        self.tolerance = float(config.get("tolerance_m", 0.06))
        self.gate = float(config.get("match_gate_m", 0.25))
        self.ambiguity = float(config.get("ambiguity_m", 0.03))
        self.minimum = float(config.get("min_confidence", 0.35))
        if (type(self.capacity) is not int or not 1 <= self.capacity <= 32
                or not all(math.isfinite(x) for x in (self.skew, self.age, self.tolerance,
                                                     self.gate, self.ambiguity, self.minimum))
                or not 0 < self.skew < self.age <= 10
                or not 0 < self.tolerance < self.gate <= 5
                or not 0 <= self.ambiguity < self.gate or not 0 <= self.minimum <= 1):
            raise ValueError("invalid_buffer_or_thresholds")
        self.skew_ns = ms_to_ns(raw_skew_ms, ceil=False)
        if self.skew_ns <= 0 or (self.live_capture and self.skew_ns > 40_000_000):
            raise ValueError("invalid_buffer_or_thresholds")
        self.time_error_ms = config.get("time_error_ms")
        if self.time_error_ms is not None and (type(self.time_error_ms) not in (int, float)
                or not math.isfinite(self.time_error_ms)
                or not 0 <= self.time_error_ms < raw_skew_ms):
            raise ValueError("invalid measured time_error_ms")
        self.time_error_ns = (None if self.time_error_ms is None
                              else ms_to_ns(self.time_error_ms, ceil=True))
        if self.time_error_ns is not None and self.time_error_ns >= self.skew_ns:
            raise ValueError("invalid measured time_error_ms")
        self.start_ns = time.time_ns()
        self.cutover_ns = 0
        self.identities = [None, None]
        self.rgb_high = [0, 0]
        self.retired = [deque(maxlen=64), deque(maxlen=64)]
        self.latest_sequence = [{role: 0 for role in FORMATS} for _ in self.ids]
        self.headers = [{role: OrderedDict() for role in FORMATS} for _ in self.ids]
        self.recovering = False
        topics = config.get("topics")
        self.objects_connected = ([True, True] if topics is None
                                  else ["objects" in topics.get(side, {}) for side in "ab"])
        self.calibration_version = None
        self.buffers = [{role: OrderedDict() for role in FORMATS} for _ in self.ids]
        self.latest = [{role: 0 for role in FORMATS} for _ in self.ids]
        self.received = [{role: 0.0 for role in FORMATS} for _ in self.ids]
        self.rejected = [None, None]
        self._comparison = None
        self.cameras = None
        self.depth_registered = False
        self.epipolar_px = float(config.get("epipolar_tolerance_px", 5))
        if not 0 < self.epipolar_px <= 100:
            raise ValueError("invalid epipolar_tolerance_px")
        self.calibration_reason = "missing_calibration"
        if "calibration" in config:
            try:
                records = [config["calibration"][i] for i in self.ids]
                if records[0]["world_frame"] != records[1]["world_frame"]:
                    raise ValueError("different_world_frames")
                if self.live_capture:
                    versions = [r["calibration_version"] for r in records]
                    if (not isinstance(versions[0], str) or not versions[0]
                            or versions[0] != versions[1]
                            or [r["device_id"] for r in records] != self.device_ids):
                        raise ValueError("calibration_source_or_version_mismatch")
                self.cameras = [calibration(r, i, require_registered=False)
                                for r, i in zip(records, self.ids)]
                for intrinsics, pose, *_ in self.cameras:
                    intrinsics.setflags(write=False)
                    pose.setflags(write=False)
                self.depth_registered = all(r.get("depth_registered") is True for r in records)
                if self.live_capture:
                    self.calibration_version = versions[0]
            except (TypeError, ValueError, KeyError, OverflowError):
                self.calibration_reason = "invalid_calibration"

    def _invalidate(self, cutoff):
        self.invalidation_epoch += 1
        self.cutover_ns = max(self.cutover_ns, cutoff)
        for buffers in (*self.buffers, *self.headers):
            for buffer in buffers.values():
                buffer.clear()
        self._comparison = None

    def _reject_capture(self, side, role, reason):
        self.rejected[side] = reason
        if role == "rgb":
            if self.share_failure:
                self.share_failure(self, side, reason)
            else:
                self._invalidate(max(self.rgb_high) + 1)
                self.failure_invalidated = True
        return False

    def _check_static_capture(self, side, role, source):
        identity = capture_identity(source.get("frame_id"))
        if not identity or not identity["frame_valid"] or source.get("frame_valid") is False:
            self._reject_capture(side, role, "invalid_or_offline_capture_frame")
            return None
        if (identity["camera_id"] != self.ids[side]
                or identity["optical_frame_id"] != self.optical[side]
                or identity["device_id"] != self.device_ids[side]):
            self._reject_capture(side, role, "capture_camera_or_device_mismatch")
            return None
        session, clock = identity["capture_session_id"], identity["timestamp_source"]
        other = self.identities[1 - side]
        if (other is not None and session == other[0]) or (
                self.check_shared_session
                and self.check_shared_session((self.ids[side], self.device_ids[side]), session)):
            self._reject_capture(side, role, "capture_session_reused_between_cameras")
            return None
        current = self.identities[side]
        if current is not None and session == current[0] and clock != current[1]:
            self._reject_capture(side, role, "config_mismatch")
            return None
        return identity

    def _accept_capture(self, side, role, source, stamp, identity=None):
        if identity is None:
            identity = self._check_static_capture(side, role, source)
            if identity is None:
                return False
        session, clock = identity["capture_session_id"], identity["timestamp_source"]
        if self.share_capture and not self.share_capture(self, side, role, identity, stamp):
            return False
        if (session, clock) != self.identities[side]:
            if (role != "rgb" or stamp <= self.rgb_high[side] or session in self.retired[side]
                    or (self.identities[side] is not None and session == self.identities[side][0])):
                return False
            if self.identities[side] is not None:
                self.retired[side].append(self.identities[side][0])
                self._invalidate(stamp)
            self.identities[side] = (session, clock)
            self.latest_sequence[side] = {stream: 0 for stream in FORMATS}
        sequence = identity["frame_sequence"]
        if sequence <= self.latest_sequence[side][role]:
            return False
        if role == "rgb":
            self.rgb_high[side] = stamp
        self.latest_sequence[side][role] = sequence
        return True

    def _has_side_evidence(self, side, now):
        rgb_headers = self.headers[side]["rgb"]
        if not self.objects_connected[side]:
            return any(0 <= now - stamp / 1e9 <= self.age for stamp in rgb_headers)
        obj_headers = self.headers[side]["objects"]
        return any(
            0 <= now - stamp / 1e9 <= self.age and obj_headers.get(stamp) == tag
            for stamp, tag in rgb_headers.items()
        )

    def ingest(self, side, role, source, data, now):
        if not self.live_capture:
            self.received[side][role] = now
        if not isinstance(source, dict):
            if self.live_capture:
                self._reject_capture(side, role, "missing_capture_provenance")
            else:
                self.rejected[side] = "missing_capture_provenance"
            return
        stamp = source.get("stamp_ns")
        if self.live_capture and source.get("frame_valid") is False:
            self._accept_capture(side, role, source, stamp)
            return
        if (type(stamp) is not int or not max(self.start_ns, self.cutover_ns) <= stamp < 2**63
                or not 0 <= now - stamp / 1e9 <= self.age):
            self.rejected[side] = "source_timestamp_outside_live_window"
            return
        if not self.live_capture and source.get("frame_id") != f"{self.ids[side]}@{self.session}":
            self.rejected[side] = "unverified_camera_or_session"
            return
        identity = None
        if self.live_capture and role == "rgb":
            identity = self._check_static_capture(side, role, source)
            if identity is None:
                return
        if stamp <= self.latest[side][role]:
            return
        if role == "depth":
            data.setflags(write=False)
        elif role == "objects":
            data = freeze(data)
        if self.live_capture and not self._accept_capture(side, role, source, stamp, identity):
            return
        last = self.received[side][role]
        if self.live_capture and role in ("rgb", "objects") and last and now - last > self.age and not self.recovering:
            self._invalidate(stamp)
            self.recovering = True
        self.received[side][role] = now
        self.rejected[side] = None
        self.latest[side][role] = stamp
        buffer = self.buffers[side][role]
        headers = self.headers[side][role]
        buffer[stamp] = data
        headers[stamp] = source.get("frame_id")
        if len(buffer) > self.capacity:
            buffer.popitem(last=False)
            headers.popitem(last=False)
        if (self.session_changed or self.failure_invalidated) and all(
                self._has_side_evidence(s, now) for s in (0, 1)):
            self.session_changed = False
            self.failure_invalidated = False

    def snapshot_view(self, now):
        # Payloads are owned by ingest and never edited after insertion. Pin references
        # independently of eviction, without copying full resolution depth maps.
        frames = []
        for streams, headers in zip(self.buffers, self.headers):
            side = {}
            for stamp, tag in headers["rgb"].items():
                if not 0 <= now - stamp / 1e9 <= self.age:
                    continue
                objects = streams["objects"].get(stamp) if headers["objects"].get(stamp) == tag else None
                depth = streams["depth"].get(stamp) if headers["depth"].get(stamp) == tag else None
                side[stamp] = Frame(tag, objects, depth)
            frames.append(MappingProxyType(side))
        return SnapshotView(
            now=now, invalidation_epoch=self.invalidation_epoch, ids=self.ids, frames=tuple(frames),
            identities=tuple(self.identities), received=tuple(MappingProxyType(dict(r)) for r in self.received),
            rejected=tuple(self.rejected), objects_connected=tuple(self.objects_connected),
            start_ns=self.start_ns, live_capture=self.live_capture, session_changed=self.session_changed,
            failure_invalidated=self.failure_invalidated,
            age=self.age, skew=self.skew, skew_ns=self.skew_ns,
            time_error_ms=self.time_error_ms, time_error_ns=self.time_error_ns,
            cameras=tuple(self.cameras) if self.cameras else None,
            calibration_version=self.calibration_version, calibration_reason=self.calibration_reason,
            depth_registered=self.depth_registered, epipolar_px=self.epipolar_px,
            tolerance=self.tolerance, gate=self.gate, ambiguity=self.ambiguity, minimum=self.minimum)

    def result(self, now):
        for streams, headers in zip(self.buffers, self.headers):
            for role, buffer in streams.items():
                while buffer and now - next(iter(buffer)) / 1e9 > self.age:
                    stamp, _ = buffer.popitem(last=False)
                    headers[role].pop(stamp, None)
        view = self.snapshot_view(now)
        if view.stale_side() is not None:
            if self.live_capture and not self.recovering:
                self._invalidate(int(now * 1e9))
                self.recovering = True
        else:
            self.recovering = False
        return view.latest(self)


@dataclass(frozen=True)
class Frame:
    tag: str
    objects: MappingProxyType | None
    depth: np.ndarray | None


@dataclass(frozen=True)
class SnapshotView:
    now: float
    invalidation_epoch: int
    ids: tuple
    frames: tuple
    identities: tuple
    received: tuple
    rejected: tuple
    objects_connected: tuple
    start_ns: int
    live_capture: bool
    session_changed: bool
    failure_invalidated: bool
    age: float
    skew: float
    skew_ns: int
    time_error_ms: float | None
    time_error_ns: int | None
    cameras: tuple | None
    calibration_version: str | None
    calibration_reason: str
    depth_registered: bool
    epipolar_px: float
    tolerance: float
    gate: float
    ambiguity: float
    minimum: float

    def base(self):
        return dict(state="insufficient_evidence", camera_a_id=self.ids[0],
                    camera_b_id=self.ids[1], timestamp=self.now, matched_targets=[],
                    unmatched_targets=[], position_residual_m=None, freshness_ms=None,
                    camera_ages_ms=[], three_view_identity_closure=False,
                    time_offset_ms=None, confidence=0.0, reason="awaiting_synchronized_frames",
                    capability_level=0 if self.cameras is None else 1,
                    calibration_version=self.calibration_version, sync_status="waiting",
                    capture_sessions=[i[0] if i else None for i in self.identities],
                    timestamp_sources=[i[1] if i else None for i in self.identities],
                    capture_frames=[], time_error_ms=self.time_error_ms)

    def stale_side(self):
        return next((i for i, r in enumerate(self.received)
                     if self.now - (r["rgb"] or self.start_ns / 1e9) > self.age), None)

    def complete(self, side):
        return {t: f.tag for t, f in self.frames[side].items() if f.objects is not None}

    @property
    def latest_result(self):
        return self.latest()

    def _latest_with_pair(self, runtime=None):
        result = self.base()
        stale = self.stale_side()
        if stale is not None:
            result.update(state="stale", sync_status="stale",
                          reason=f"camera_{'ab'[stale]}_rgb_stream_stale")
            return result, ()
        candidates = [p for p in product(self.complete(0), self.complete(1))
                      if abs(p[0]-p[1]) <= self.skew_ns]
        if candidates:
            def rank(pair):
                depth = all(self.frames[i][t].depth is not None for i, t in enumerate(pair))
                return (depth if runtime is not None else False, min(pair), -abs(pair[0]-pair[1]))
            chosen = max(candidates, key=rank)
            return self.evaluate(chosen, runtime), chosen
        if all(self.frames):
            nearest = min(product(*self.frames), key=lambda p: (abs(p[0]-p[1]), -min(p)))
            self._record_pair(result, nearest)
            if abs(nearest[0] - nearest[1]) > self.skew_ns:
                result.update(reason="cross_view_time_offset_exceeded", sync_status="offset_exceeded")
            else:
                for i, r in enumerate(self.received):
                    if not self.objects_connected[i]:
                        result["reason"] = f"camera_{'ab'[i]}_objects_not_connected"
                        break
                    if self.now - (r["objects"] or self.start_ns / 1e9) > self.age:
                        result["reason"] = f"camera_{'ab'[i]}_objects_stream_stale"
                        break
            return result, nearest
        if any(self.rejected):
            result["reason"] = next(r for r in self.rejected if r)
        elif self.session_changed:
            result["reason"] = "session_changed"
        return result, ()

    def latest(self, runtime=None):
        return self._latest_with_pair(runtime)[0]

    def evaluate(self, pair, runtime=None):
        result = self.base()
        a, b = pair
        bounded = self._record_pair(result, pair)
        if abs(a - b) > self.skew_ns:
            result.update(reason="cross_view_time_offset_exceeded", sync_status="offset_exceeded")
            return result
        if any(self.frames[i][stamp].objects is None for i, stamp in enumerate(pair)):
            result["reason"] = "missing_objects"
            return result
        if self.cameras is None:
            result["reason"] = self.calibration_reason
            return result
        if self.live_capture and not bounded:
            result.update(reason="capture_clock_error_unverified_or_exceeds_limit", sync_status="unqualified")
            return result
        objects, depths = [], []
        depth_problem = None if self.depth_registered else "registered_depth_unverified"
        for side, stamp in enumerate((a, b)):
            frame = self.frames[side][stamp]
            payload = frame.objects
            src_size = payload.get("source_size")
            if (not isinstance(src_size, (list, tuple)) or len(src_size) != 2
                    or any(type(v) is not int for v in src_size)
                    or tuple(src_size) != tuple(self.cameras[side][2:4])):
                result["reason"] = f"camera_{'ab'[side]}_calibration_size_mismatch"
                return result
            objects.append(payload["objects"])
            if frame.depth is None:
                depth_problem = depth_problem or f"camera_{'ab'[side]}_aligned_depth_unavailable"
            else:
                depth = frame.depth
                if not np.any(np.isfinite(depth) & (depth > 0)):
                    depth_problem = depth_problem or f"camera_{'ab'[side]}_depth_invalid"
                depths.append(depth)
        if depth_problem:
            result.update(reason=depth_problem,
                          epipolar_candidate_count=epipolar_candidates(
                              objects, self.cameras, self.epipolar_px))
            return result
        if runtime is not None and runtime._comparison and runtime._comparison[0] == pair:
            comparison = runtime._comparison[1]
        else:
            comparison = thaw(compare(
                objects, depths, self.cameras, self.tolerance, self.gate,
                self.ambiguity, self.minimum))
            if runtime is not None:
                runtime._comparison = (pair, comparison)
        result.update(comparison, capability_level=2)
        return result

    def _record_pair(self, result, pair):
        a, b = pair
        ages = [round((self.now - t / 1e9) * 1000, 3) for t in pair]
        result.update(camera_ages_ms=ages, freshness_ms=max(ages))
        result.update(timestamp=max(a, b) / 1e9, time_offset_ms=abs(a-b) / 1e6)
        if self.live_capture:
            result["capture_frames"] = [
                {"capture_timestamp_ns": stamp,
                 **capture_identity(self.frames[side][stamp].tag)}
                for side, stamp in enumerate((a, b))]
        bounded = (self.time_error_ns is not None
                   and (not self.live_capture
                        or (all(self.identities) and self.identities[0][1] == self.identities[1][1]))
                   and self.time_error_ns + abs(a - b) <= self.skew_ns)
        result["sync_status"] = ("legacy_session" if not self.live_capture
                                 else "bounded" if bounded else "unqualified")
        return bounded


def evaluate_selected_pair(view, a_stamp, b_stamp):
    return view.evaluate((a_stamp, b_stamp))


def common_window(views):
    # The wire tag encodes camera, optical frame, device, session, sequence and
    # clock. Intersecting (stamp, tag) preserves all seven provenance fields.
    common = {}
    clocks = set()
    for view in views.values():
        if view.stale_side() is not None:
            return "stale", None, None, None
        for side, camera in enumerate(view.ids):
            frames = set(view.complete(side).items())
            if not frames:
                if view.failure_invalidated and any(view.rejected):
                    return next(r for r in view.rejected if r), None, None, None
                if view.session_changed:
                    return "session_changed", None, None, None
                if any(view.rejected):
                    return next(r for r in view.rejected if r), None, None, None
                if view.received[side]["rgb"] and not view.frames[side]:
                    return "stale", None, None, None
                return ("missing_objects" if view.frames[side] else "missing_rgb"), None, None, None
            clocks.add(view.identities[side][1])
            common.setdefault(camera, frames.copy()).intersection_update(frames)
    if len(clocks) != 1:
        return "config_mismatch", None, None, None
    if not all(common.values()):
        return "shared_camera_frame_mismatch", None, None, None

    bounded = all(v.time_error_ms is not None for v in views.values())
    best = rejection = None
    for triple in product(*common.values()):
        frames_by_cam = {camera: item for camera, item in zip(common, triple)}
        stamps = {camera: item[0] for camera, item in frames_by_cam.items()}
        first = min(stamps.values())
        span_ns = max(stamps.values()) - first
        span = span_ns / 1e6
        offsets = [(abs(stamps[v.ids[0]] - stamps[v.ids[1]]),
                    min(40_000_000, v.skew_ns), v.time_error_ns) for v in views.values()]
        known_bounds = [(delta_ns + err_ns) / 1e6 for delta_ns, _, err_ns in offsets if err_ns is not None]
        max_bound = round(max(known_bounds), 3) if known_bounds else None
        if span_ns > 40_000_000:
            reason = "global_time_span_exceeded"
        elif any(delta_ns > limit_ns for delta_ns, limit_ns, _ in offsets):
            reason = "pair_time_offset_exceeded"
        elif any(err_ns is not None and delta_ns + err_ns > limit_ns for delta_ns, limit_ns, err_ns in offsets):
            reason = "bounded_time_offset_exceeded"
        else:
            rank = (first, -span_ns, tuple(stamps.values()))
            if best is None or rank > best[0]:
                best = rank, frames_by_cam, span, max_bound
            continue
        rank = (span_ns, -first, reason, max_bound, span)
        if rejection is None or rank[:3] < rejection[:3]:
            rejection = rank
    if best:
        return ("synchronized_bounded" if bounded else "synchronized_unbounded_clock",
                best[1], best[2], best[3])
    return rejection[2], None, rejection[4], rejection[3]


def valid_group(group):
    return isinstance(group, str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,64}", group)


def validate_topic(topic):
    if not isinstance(topic, str) or not re.fullmatch(r"/[A-Za-z][A-Za-z0-9_]*(?:/[A-Za-z][A-Za-z0-9_]*)*", topic):
        raise ValueError("invalid output_topic")
    return topic


@dataclass
class Session:
    session_id: str
    clock: str
    rgb_high_ns: int
    cutover_ns: int
    retired: deque = field(default_factory=lambda: deque(maxlen=64))
    epoch: int = 1


@dataclass
class Instance:
    key: str
    node_name: str
    output_topic: str
    rig_json: str = ""
    config: dict = field(default_factory=dict)
    bindings: dict = field(default_factory=dict)
    group_id: str | None = None
    node: object = None
    sync: Synchronizer | None = None
    generation: int = 0
    error: str = ""
    _stopped_epoch: int = 0

    @property
    def invalidation_epoch(self):
        return self.sync.invalidation_epoch if self.sync else self._stopped_epoch


def ports(bindings=None, output=None):
    inputs = []
    for side in "ab":
        for role, fmt in FORMATS.items():
            port = {"format": fmt, "desc": f"Camera {side.upper()} {role}"}
            if bindings and (side, role) in bindings:
                port["topic"] = bindings[side, role]
            inputs.append(port)
    out = {"format": "data/json", "desc": "跨视角一致性"}
    if output:
        out["topic"] = output
    return {"topic_in": inputs, "topic_out": [out]}


class CrossViewObjectConsistencyPlugin:
    PREFIX = NAME

    def __init__(self, config, executor):
        self._executor = executor
        self._default_topic = config.get("topic", f"/perception/{NAME}/state")
        self._lock = threading.RLock()
        self._lifecycle = threading.Lock()
        self._instances = {}
        self._shared_sessions = {}
        if config.get("rig_json"):
            self.dispatch(NAME, dict(action="config", rig_json=config["rig_json"]))

    def get_tools(self):
        return [{
            "name": NAME, "type": "processor", "multiInstance": True,
            "description": "双视角目标时空一致性诊断",
            "inputSchema": {"type": "object", "required": ["action"], "properties": {
                "action": {"type": "string", "enum": ["start", "stop", "info", "config", "snapshot"]},
                "mode": {"type": "string", "enum": ["pair", "all_pairs"], "default": "pair"},
                "group_id": {"type": "string"},
                "expected_pairs": {"type": "array", "minItems": 3, "maxItems": 3, "items": {
                    "type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "string"}}},
                "target_instance_id": {"type": "string"},
            }, "x-action-params": {
                "info": {"params": [], "description": "读取当前一致性诊断"},
                "snapshot": {"params": ["mode", "group_id", "expected_pairs", "target_instance_id"],
                             "readOnly": True,
                             "description": "只读查询单个双视角实例或三相机组合共同窗口的一致性快照（不执行三视角身份闭合）"},
            }},
            "configSchema": {"type": "object", "required": ["rig_json"], "properties": {
                "rig_json": {"type": "string", "scope": "instance", "default": "",
                             "description": "双视角相机 ID、采集会话、ROS topic 和标定 JSON"},
            }},
            **ports(),
        }]

    def start(self):
        pass  # Wait for canvas wiring.

    def _stop(self, inst):
        with self._lock:
            node = inst.node
            if inst.sync:
                inst.sync._invalidate(0)
                inst._stopped_epoch = inst.invalidation_epoch
            inst.node = inst.sync = None
            inst.bindings = {}
            inst.error = ""
        if node is not None:
            dispose_node(self._executor, node)

    def stop(self):
        with self._lifecycle:
            for inst in self._instances.values():
                self._stop(inst)

    def _default_output(self, inst):
        return f"/perception/{NAME}/{inst.node_name}/state" if inst.key else self._default_topic

    def _info(self, inst):
        if inst.error:
            return {"state": "error", "error": inst.error}
        result = ports(inst.bindings, inst.output_topic)
        if not inst.sync:
            result.update(state="idle", preview=True)
            result["topic_out"][0]["preview"] = True
        else:
            result.update(state="running", diagnostic=inst.sync.snapshot_view(time.time()).latest_result)
        return result

    def dispatch(self, name, args):
        if name != NAME:
            return None
        args = args or {}
        key = (args.get("instance_id") or "").strip()
        action = args.get("action", "info")
        if action == "snapshot":
            return self._snapshot(key, args)
        with self._lifecycle:
            with self._lock:
                if key not in self._instances:
                    safe = re.sub("[^A-Za-z0-9_]", "_", key)[:48]
                    token = f"cvoc_{safe}_{hashlib.sha256(key.encode()).hexdigest()[:8]}"
                    inst = Instance(key, token if key else NAME, "")
                    inst.output_topic = self._default_output(inst)
                    self._instances[key] = inst
                inst = self._instances[key]
            if action == "stop":
                self._stop(inst)
            elif action in ("config", "start"):
                try:
                    return self._configure(inst, action, args)
                except Exception as exc:
                    if not inst.sync:
                        inst.error = str(exc) or type(exc).__name__
                    return dict(state="error", adapter_ok=False, error=str(exc) or type(exc).__name__)
            elif action != "info":
                return dict(state="error", error="unsupported action")
            with self._lock:
                return self._info(inst)

    def _configure(self, inst, action, args):
        raw = args.get("rig_json", (args.get("instance_config") or {}).get("rig_json", inst.rig_json))
        connected = set(args.get("input_topics") or [])
        if args.get("input_topic"):
            connected.add(args["input_topic"])
        if inst.sync:
            if action == "config" and raw != inst.rig_json:
                raise ValueError("stop card before changing rig")
            if action == "start":
                if raw != inst.rig_json or connected != set(inst.bindings.values()):
                    raise ValueError("stop card before changing rig or input topics")
                with self._lock:
                    return self._info(inst)
        config = json.loads(raw)
        sync = Synchronizer(config)
        output = validate_topic(config.get("output_topic", self._default_output(inst)))
        if action == "config":
            if not inst.sync:
                inst.config, inst.rig_json = config, raw
                inst.output_topic, inst.group_id = output, config.get("group_id")
                inst.error = ""
            return dict(state="configured", calibrated=sync.cameras is not None)

        bindings = {(side, role): topic for side in "ab"
                    for role, topic in config["topics"][side].items()}
        if (any((side, "rgb") not in bindings for side in "ab")
                or any(role not in FORMATS for _, role in bindings)
                or len(connected) != len(bindings) or set(bindings.values()) != connected
                or output in connected):
            raise ValueError("rig topics must match connected canvas topics exactly")
        for other in self._instances.values():
            if other.sync and (other.node_name == inst.node_name or other.output_topic == output
                               or output in other.bindings.values() or other.output_topic in connected):
                raise ValueError("node or topic conflict")
        sync.key = inst.key
        sync.share_capture = self._share_capture
        sync.share_failure = self._share_failure
        sync.check_shared_session = self._session_in_use_by_other_camera
        node = self._open(inst.node_name, output, sync, bindings)
        with self._lock:
            inst.config, inst.rig_json = config, raw
            inst.output_topic, inst.group_id = output, config.get("group_id")
            inst.generation += 1
            sync.invalidation_epoch = inst.invalidation_epoch
            inst.node, inst.sync, inst.bindings = node, sync, bindings
            inst.error = ""
            return self._info(inst)

    def _open(self, name, output, sync, bindings):
        from rclpy.node import Node
        from rclpy.qos import qos_profile_sensor_data
        from sensor_msgs.msg import CompressedImage
        from std_msgs.msg import String

        node = Node(name)
        try:
            publisher = node.create_publisher(String, output, 10)
            for (side, role), topic in bindings.items():
                kind = String if role == "objects" else CompressedImage
                node.create_subscription(
                    kind, topic, lambda msg, s="ab".index(side), r=role: self._receive(sync, s, r, msg),
                    qos_profile_sensor_data,
                )
            node.create_timer(0.2, lambda: self._publish(sync, publisher, String))
            self._executor.add_node(node)
        except Exception:
            dispose_node(self._executor, node)
            raise
        return node

    def _peers(self, camera):
        for inst in self._instances.values():
            peer = inst.sync
            if peer and peer.live_capture:
                for i, binding in enumerate(zip(peer.ids, peer.device_ids)):
                    if binding == camera:
                        yield peer, i

    def _session_in_use_by_other_camera(self, camera, session):
        if any(other_cam != camera and entry.session_id == session
               for other_cam, entry in self._shared_sessions.items()):
            return True
        return any(
            peer.identities[1 - i] is not None and peer.identities[1 - i][0] == session
            for peer, i in self._peers(camera)
        )

    def _share_failure(self, sync, side, reason):
        camera = sync.ids[side], sync.device_ids[side]
        for peer, i in self._peers(camera):
            peer.rejected[i] = reason
            peer._invalidate(max(peer.rgb_high) + 1)
            peer.failure_invalidated = True

    def _share_capture(self, sync, side, role, identity, stamp):
        # Called with the receive lock held. Sequence deduplication stays local.
        camera = sync.ids[side], sync.device_ids[side]
        session, clock = identity["capture_session_id"], identity["timestamp_source"]
        shared = self._shared_sessions.get(camera)
        if shared is None:
            if role != "rgb":
                return False
            self._shared_sessions[camera] = Session(session, clock, stamp, 0)
        elif shared.session_id == session:
            if stamp < shared.cutover_ns:
                return False
            if shared.clock != clock:
                return sync._reject_capture(side, role, "config_mismatch")
            if role == "rgb" and identity["frame_sequence"] > sync.latest_sequence[side][role]:
                shared.rgb_high_ns = max(shared.rgb_high_ns, stamp)
        else:
            if role != "rgb" or session in shared.retired or stamp <= shared.rgb_high_ns:
                return False
            shared.retired.append(shared.session_id)
            shared.session_id, shared.clock = session, clock
            shared.rgb_high_ns = shared.cutover_ns = stamp
            shared.epoch += 1
            for peer, i in self._peers(camera):
                peer._invalidate(stamp)
                peer.session_changed = True
                peer.rejected[i] = None
                peer.identities[i] = (session, clock)
                peer.latest_sequence[i] = dict.fromkeys(FORMATS, 0)
        return True

    def _select(self, key, args):
        group = args.get("group_id")
        expected = args.get("expected_pairs")
        if "group_id" in args and not valid_group(group):
            raise ValueError("config_mismatch")
        if "expected_pairs" in args:
            if (not isinstance(expected, list) or len(expected) != 3
                    or any(not isinstance(p, list) or len(p) != 2
                           or not all(isinstance(i, str) and i for i in p)
                           or p[0] == p[1] for p in expected)):
                raise ValueError("invalid_expected_pairs")
            expected = set(map(frozenset, expected))
            if len(expected) != 3 or len(set.union(set(), *expected)) != 3:
                raise ValueError("invalid_expected_pairs")
        elif group is None and "instance_id" in args and key in self._instances:
            group = self._instances[key].group_id
        selected = {k: inst for k, inst in self._instances.items()
                    if inst.sync and (group is None or inst.group_id == group)
                    and (expected is None or frozenset(inst.sync.ids) in expected)}
        edges = {frozenset(i.sync.ids) for i in selected.values()}
        if len(selected) != 3 or len(edges) != 3 or len(set.union(set(), *edges)) != 3:
            raise ValueError("ambiguous_group")
        if ("instance_id" in args and key not in selected
                or len({i.group_id for i in selected.values()}) != 1):
            raise ValueError("config_mismatch")
        known = {}
        for inst in selected.values():
            sync = inst.sync
            if not sync.live_capture:
                raise ValueError("legacy_session_not_eligible")
            for side, camera in enumerate(sync.ids):
                binding = (sync.device_ids[side], sync.optical[side], inst.bindings["ab"[side], "rgb"])
                if known.setdefault(camera, binding) != binding:
                    raise ValueError("config_mismatch")
        return selected

    def _versions(self, selected):
        versions = {}
        for key, inst in selected.items():
            sync = inst.sync
            if sync is None:
                return None
            epochs = ()
            if sync.live_capture:
                epochs = tuple(shared.epoch if (shared := self._shared_sessions.get(pair)) else 0
                               for pair in zip(sync.ids, sync.device_ids))
            versions[key] = (inst.generation, inst.invalidation_epoch, epochs)
        return versions

    def _snapshot(self, key, args):
        mode = args.get("mode", "pair")
        if mode == "pair":
            target = args.get("target_instance_id", key)
            with self._lock:
                inst = self._instances.get(target.strip()) if isinstance(target, str) else None
                if not inst or not inst.sync:
                    return dict(state="error", error="instance_not_running", three_view_identity_closure=False)
                selected = {inst.key: inst}
                versions = self._versions(selected)
                view = inst.sync.snapshot_view(time.time())
            result, pair_stamps = view._latest_with_pair()
            with self._lock:
                end = time.time()
                rgb_stale = result["state"] != "stale" and any(
                    end - (r["rgb"] or view.start_ns / 1e9) > view.age
                    for r in view.received
                )
                if (versions != self._versions(selected)
                        or any(not 0 <= end - stamp / 1e9 <= view.age for stamp in pair_stamps)
                        or rgb_stale):
                    return dict(state="error", error="snapshot_invalidated", three_view_identity_closure=False)
            return dict(result, instance_id=inst.key)
        if mode != "all_pairs":
            return dict(state="error", error="unsupported mode", three_view_identity_closure=False)

        output = dict(mode="all_pairs", observed_at=time.time(), group_id=args.get("group_id"),
                      three_view_identity_closure=False, pairs_latest=[], round_pairs=[])
        alignment = output["round_alignment"] = dict(
            clock_error_verified=False, three_view_identity_closure=False,
            global_time_span_ms=None, max_bounded_offset_ms=None,
            shared_frames={}, camera_ages_ms={}, earliest_freshness_ms=None,
            invalidated_pairs=[], unaffected_pairs=[])
        with self._lock:
            try:
                selected = self._select(key, args)
            except ValueError as exc:
                alignment.update(status=str(exc))
                return output
            now = time.time()
            output["observed_at"] = now
            output["group_id"] = next(iter(selected.values())).group_id
            versions = self._versions(selected)
            views = {k: inst.sync.snapshot_view(now) for k, inst in selected.items()}

        output["pairs_latest"] = [dict(v.latest_result, instance_id=k, async_only=True)
                                  for k, v in views.items()]
        invalidated = [
            item["instance_id"] for item in output["pairs_latest"]
            if views[item["instance_id"]].session_changed
            or views[item["instance_id"]].failure_invalidated
            or item["state"] == "stale"
            or item["reason"] in ("session_changed", "invalid_or_offline_capture_frame",
                                  "capture_camera_or_device_mismatch",
                                  "capture_session_reused_between_cameras")]
        unaffected = [item["instance_id"] for item in output["pairs_latest"]
                      if item["instance_id"] not in invalidated]
        status, shared_items, span, max_bound = common_window(views)
        stamps = {c: item[0] for c, item in shared_items.items()} if shared_items else None
        shared_frames = ({c: {"capture_timestamp_ns": item[0], **capture_identity(item[1])}
                          for c, item in shared_items.items()} if shared_items else {})
        ages = ({c: round((now - t / 1e9) * 1000, 3) for c, t in stamps.items()} if stamps else {})
        alignment.update(
            status=status, global_time_span_ms=span, max_bounded_offset_ms=max_bound,
            clock_error_verified=status == "synchronized_bounded",
            shared_frames=shared_frames, camera_ages_ms=ages,
            earliest_freshness_ms=max(ages.values()) if ages else None,
            invalidated_pairs=invalidated, unaffected_pairs=unaffected)
        if stamps:
            output["round_pairs"] = [
                dict(evaluate_selected_pair(v, *(stamps[c] for c in v.ids)), instance_id=k)
                for k, v in views.items()]
        with self._lock:
            end = time.time()
            changed = self._versions(selected) != versions
            # A duplicate edge could have started while the shared lock was released.
            try:
                changed = changed or self._select(key, args).keys() != selected.keys()
            except ValueError:
                changed = True
            expired_instances = {
                k for i, k in enumerate(selected)
                if output["pairs_latest"][i]["state"] != "stale" and (
                    any(not 0 <= end - f["capture_timestamp_ns"] / 1e9 <= views[k].age
                        for f in output["pairs_latest"][i]["capture_frames"])
                    or any(end - (r["rgb"] or views[k].start_ns / 1e9) > views[k].age
                           for r in views[k].received)
                )
            }
            round_expired = bool(stamps) and not 0 <= end - min(stamps.values()) / 1e9 <= min(
                v.age for v in views.values())
            if changed or round_expired:
                alignment.update(status="round_invalidated_during_evaluation",
                                 clock_error_verified=False, shared_frames={},
                                 camera_ages_ms={}, earliest_freshness_ms=None)
                output["round_pairs"] = []
            if changed or round_expired or expired_instances:
                inv_during = set(alignment["invalidated_pairs"])
                for i, (k, inst) in enumerate(selected.items()):
                    inst_changed = (not inst.sync
                                    or (inst.generation, inst.invalidation_epoch) != versions[k][:2])
                    if inst_changed or k in expired_instances:
                        inv_during.add(k)
                        output["pairs_latest"][i] = dict(views[k].base(), instance_id=k, async_only=True,
                                                        reason="evidence_invalidated")
                alignment["invalidated_pairs"] = [k for k in selected if k in inv_during]
                alignment["unaffected_pairs"] = [k for k in selected if k not in inv_during]
        return output

    def _receive(self, sync, side, role, msg):
        with self._lock:
            if self._instances[sync.key].sync is not sync:
                return
            now = time.time()
            try:
                if role == "objects":
                    if len(msg.data) > 262144:
                        return
                    payload = json.loads(msg.data)
                    source = payload.get("source")
                    objects = payload["objects"]
                    if (not isinstance(objects, list) or len(objects) > 64
                            or any(not isinstance(obj, dict) for obj in objects)):
                        return
                else:
                    source = source_header(msg.header)
                    payload = None
                    if role == "rgb" and sync.live_capture and source and source.get("frame_valid") is False:
                        sync.ingest(side, role, source, None, now)
                        return
                    if role == "rgb" and (not msg.data or "jpeg" not in msg.format.lower()):
                        return
                    if role == "depth":
                        if msg.format != "16UC1; compressedDepth zlib":
                            return
                        payload = decode_depth(msg.data)
                sync.ingest(side, role, source, payload, now)
            except (AttributeError, TypeError, ValueError, KeyError, RecursionError, zlib.error):
                return

    def _publish(self, sync, publisher, message_type):
        with self._lock:
            if self._instances[sync.key].sync is sync:
                message = message_type()
                message.data = json.dumps(sync.result(time.time()), allow_nan=False)
                publisher.publish(message)
