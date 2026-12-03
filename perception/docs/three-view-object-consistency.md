# Three-view PiPER wiring and acceptance

The existing tool name remains `cross_view_object_consistency`. `camera_ids`
accepts two or three distinct IDs. A/B port positions and all dual-view result
fields remain compatible. Three views use ONE synchronizer and shared lifecycle,
not three dual processors. Configure `rig_json` before wiring. Saved config
updates refresh this card's input shape in the canvas; the first six indices
are stable. Changing a running rig still requires stopping that processor.
When reducing to two views, explicitly remove C connections before restart;
extra or missing connected topics fail closed rather than silently disappear.

| view index | RGB | Objects | optional Depth |
|---|---|---|---|
| A | 0 a_rgb | 1 a_objects | 2 a_depth |
| B | 3 b_rgb | 4 b_objects | 5 b_depth |
| C | 6 c_rgb | 7 c_objects | 8 c_depth |

For each of three real #588 outputs: connect its RGB to its own VOP and this
processor's corresponding RGB port; connect that VOP's JSON to the matching
Objects port. Leave all Depth ports empty unless depth is validated, registered,
and tagged with the exact RGB source. Merely having a D435 is not that evidence.
Use ThreeViewLive's actual configured output paths, not guessed example paths.
Its final merged implementation supports either ALOHA bridge topics or robot-domain
RealSense topics. Do not omit the relay from a claimed #588 path validation.

`topics` uses `a`, `b`, `c` maps with `rgb`, `objects`, optional `depth`.
`camera_ids`, `device_ids`, optional `optical_frame_ids`, optional `view_labels`
are equal-length lists. Optical IDs default to `<camera_id>_color_optical_frame`
for compatibility; use the actual observed optical IDs when these differ.
Labels describe operator-verified physical positions; `front` alone is not proof
of a top-mounted camera. Labels never change capture identity. Device IDs are
pinned from motus.capture/1 and physically cross-checked against source info;
no downstream identity, session or timestamp is generated or refreshed.

Generate an RGB-only candidate from SIX actual RGB/VOP topics using the existing
`tools/capture_preflight.py`: original `--a-rgb`, `--a-objects`, `--b-rgb`,
`--b-objects`, plus BOTH `--c-rgb` and `--c-objects`. Supply measured diagnostic
`--max-age-ms` and `--max-offset-ms`. The candidate includes observed optical IDs.
Failure emits no rig. A candidate does not certify physical mounting, exposure
synchronization, calibration or registered depth. Do not add a measured-clock
bound or calibration merely to get a higher capability level.

Three-view matching selects one exact RGB/VOP source per camera and checks
`max(timestamp)-min(timestamp)`, not an adjacent-view chain. Buffers are bounded.
Reopen/capture changes, invalid JPEG/JSON/provenance and gaps revoke old matching
evidence; delayed retired-session messages cannot replace the new session.
`camera_status` exposes per-view identity, validity and missing/invalid reasons.
`participating_views` names a global tuple only; otherwise it is empty, with
`partial_evidence_views` and each pair's own participating views identifying
partial evidence. Never interpret three views appearing across partial pairs
as a synchronized three-view observation.

`three_view_complete` and `source_time_valid` concern observed source/tag/time
matching only. `sync_status=unqualified` means clock uncertainty remains unproven.
`pair_diagnostics` reports A-B, A-C, B-C time offsets and evidence levels:
0 source/timing only; 1 calibrated 2D epipolar candidates; 2 registered-depth
3D pair comparisons. The top-level capability remains conservative and does not
promote pair outcomes to a global target claim. Candidate counts do not identify
a shared object. Pair ambiguity, occlusion and mismatched targets remain in each
pair's result. `association_status=pairwise_only_no_three_view_identity_claim`
and top-level empty `matched_targets` deliberately mean NO three-target grouping
or association closure claim, even when all independent pairs look consistent.

Wrist extrinsics move with the arms. Three-view geometry additionally requires
nonempty `static_pose_id` equal to `observed_pose_id`, recording the caller's
verified stationary pose. This is a declared applicability condition, not a
pose sensor or proof of arbitrary-motion support. Geometry requires common world
frame/calibration version, device binding, real intrinsics/extrinsics/rectification
and measured time error. No verified pose => geometry disabled. No verified
depth => 2D candidates at most. Legacy two-view geometric behavior is retained.

## Evidence for this implementation

Relevant perception tests, Core's actual start-project resolver tests (including
nine inputs and ThreeViewLive's three distinct output indices), and executable
Node frontend tests cover the software path. `cross_view_three_process_probe.py`
can run `processor`, `subscriber`, `publisher` as separate processes after
sourcing ROS, `PYTHONPATH=perception`, using an otherwise unused local domain.
It uses envelope-only SYNTHETIC images and fake Objects; it is not VOP inference.
A native Ubuntu22.04 x86_64 ROS Humble run on isolated domain149 received a
three_view_complete/source_time_valid result in its separate subscriber.
No deployed code/config/container/canvas was replaced for that run.

Read-only current raw-topic snapshot: front and left yielded real JPEG with
ordinary camera_f/l_color_optical_frame headers; right had zero publishers.
Thus this round cannot independently confirm the reported three complete source
contracts on those raw topics, nor front=top. No current real three-camera rig
is committed. Historical 416/420/210 #588 delivery and right tagged-header proof
remain historical evidence, not three current provenance-bearing VOP inputs.
No real VOP inference, Core/Monitor acceptance, calibration or 3D acceptance is
claimed. #424/#392 services and test layouts were not modified; no lease acquired.

Any field source/container/config/canvas replacement still needs a fresh backup,
exact diff, rollback steps and explicit confirmation. No motion, enable, home or
mode changes are part of this processor. Official PRs must remain untouched.

Validation commands (separate Python processes for the two suites):

```sh
python -m pytest perception/tests/test_cross_view_three.py perception/tests/test_cross_view_object_consistency.py perception/tests/test_vop_plugin.py perception/tests/test_capture_preflight.py -q
python -m pytest agent-core/tests/test_cross_view_three_canvas.py agent-core/tests/test_cross_view_ports_ui.py agent-core/tests/test_start_project_resolution.py -q
```

Executed results: 114 perception tests passed; 33 Core/frontend tests passed.
Node is required for executable frontend verification. Windows Core test imports
used isolated local FastAPI/OpenAI/aiohttp/multipart dependencies; no application
requirements or deployed environment were changed. See
[exact source-hashed native software evidence](three-view-software-evidence.json).
