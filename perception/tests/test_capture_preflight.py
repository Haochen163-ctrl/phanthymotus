"""Observed provenance must be sufficient before proposing a site rig."""
from tools.capture_preflight import Audit


TOPICS = {s + "_" + r: "/" + s + "/" + r for s in "ab" for r in ("rgb", "objects")}
NOW = 10_000_000_000


def source(side, sequence=1, session="c", stamp=NOW):
    return dict(frame_id=(f"motus.capture/1|{side}|{side}_optical|"
                          + session * 32 + f"|{sequence}|host_read|" + side * 32), stamp_ns=stamp)


def pair(audit, side, **kwargs):
    frame = source(side, **kwargs)
    audit.observe(side + "_rgb", frame, frame["stamp_ns"])
    audit.observe(side + "_objects", frame, frame["stamp_ns"])


def test_observed_ids_and_exact_frame_correspondence_generate_rgb_only_rig():
    audit = Audit(TOPICS, 1000)
    for side in "ab":
        pair(audit, side)
    result = audit.report(NOW, 40)
    assert result["ready"]
    assert result["rig_candidate"]["camera_ids"] == ["a", "b"]
    assert result["rig_candidate"]["device_ids"] == ["a" * 32, "b" * 32]
    assert result["rig_candidate"]["topics"]["a"] == {"rgb": "/a/rgb", "objects": "/a/objects"}
    assert "calibration" not in result["rig_candidate"]
    assert "time_error_ms" not in result["rig_candidate"]
    assert not result["exposure_sync_verified"]


def test_same_stamp_wrong_tag_cannot_match_vop_to_rgb():
    audit = Audit(TOPICS, 1000)
    audit.observe("a_rgb", source("a"), NOW)
    audit.observe("a_objects", source("a", sequence=2), NOW)
    pair(audit, "b")
    assert not audit.report(NOW, 40)["ready"]


def test_duplicate_expired_and_unlabelled_frames_are_rejected():
    audit = Audit(TOPICS, 1000)
    pair(audit, "a")
    audit.observe("a_rgb", source("a"), NOW)
    audit.observe("b_rgb", source("b", stamp=NOW - 2_000_000_000), NOW)
    audit.observe("b_rgb", dict(frame_id="piper_camera_color_optical_frame", stamp_ns=NOW), NOW)
    assert set(audit.errors) == {"a_rgb:duplicate_or_reordered", "b_rgb:stale_or_future", "b_rgb:invalid_source"}
    assert not audit.report(NOW, 40)["ready"]
    assert not audit.report(NOW + 2_000_000_000, 40)["ready"]


def test_reopen_requires_new_rgb_then_vop_and_rejects_retired_session():
    audit = Audit(TOPICS, 1000)
    for side in "ab":
        pair(audit, side)
    later = NOW + 100_000_000
    audit.observe("a_objects", source("a", session="d", stamp=later), later)
    assert audit.errors["a_objects:unconfirmed_session"] == 1
    audit.observe("a_rgb", source("a", session="d", stamp=later), later)
    assert not audit.report(later, 200)["ready"]
    audit.observe("a_objects", source("a", stamp=later), later)
    assert audit.errors["a_objects:retired_session"] == 1
    audit.observe("a_objects", source("a", session="d", stamp=later), later)
    assert audit.report(later, 200)["ready"]


def test_forged_redundant_identity_is_rejected():
    audit = Audit(TOPICS, 1000)
    audit.observe("a_rgb", {**source("a"), "device_id": "f" * 32}, NOW)
    assert audit.errors["a_rgb:source_conflict"] == 1
    assert not audit.identities


def test_two_ports_cannot_claim_one_camera_or_device():
    audit = Audit(TOPICS, 1000)
    pair(audit, "a")
    for role in ("rgb", "objects"):
        audit.observe("b_" + role, source("a"), NOW)
    assert not audit.report(NOW, 40)["ready"]


def test_offline_invalidates_previous_evidence_until_a_fresh_pair():
    audit = Audit(TOPICS, 1000)
    for side in "ab":
        pair(audit, side)
    assert audit.report(NOW, 40)["ready"]
    audit.observe("a_rgb", dict(frame_id="motus.capture/1|offline", stamp_ns=0), NOW)
    assert not audit.report(NOW, 40)["ready"]
    pair(audit, "a", sequence=2, stamp=NOW + 1_000_000)
    assert audit.report(NOW + 1_000_000, 40)["ready"]


def test_retimestamped_vop_revokes_previous_candidate():
    audit = Audit(TOPICS, 1000)
    for side in "ab":
        pair(audit, side)
    later = NOW + 10_000_000
    audit.observe("a_rgb", source("a", sequence=2, stamp=later), later)
    audit.observe("a_objects", source("a", sequence=2, stamp=later + 1), later + 1)
    assert audit.errors["a_objects:capture_stamp_conflict"] == 1
    assert not audit.report(later + 1, 40)["ready"]
    pair(audit, "a", sequence=3, stamp=later + 2)
    assert audit.report(later + 2, 40)["ready"]


def test_clock_change_cannot_reuse_previous_binding():
    audit = Audit(TOPICS, 1000)
    for side in "ab":
        pair(audit, side)
    changed = source("a", sequence=2, stamp=NOW + 1)
    changed["frame_id"] = changed["frame_id"].replace("host_read", "hardware")
    audit.observe("a_rgb", changed, NOW + 1)
    assert audit.errors["a_rgb:binding_changed"] == 1
    assert not audit.report(NOW + 1, 40)["ready"]


def test_aloha_optical_header_is_not_capture_identity():
    audit = Audit(TOPICS, 1000)
    for side in "ab":
        for role in ("rgb", "objects"):
            audit.observe(side + "_" + role,
                          dict(frame_id="camera_" + side + "_optical_frame", stamp_ns=NOW), NOW)
    result = audit.report(NOW, 40)
    assert not result["ready"]
    assert "rig_candidate" not in result
    assert all(value == 1 for value in result["errors"].values())
