

## Offline source investigation, 2026-12-01

No exact replacement for Driver #580 has been established. Do not treat this
record or similar PR titles as team confirmation. No acquisition source adapter
can be selected until the actual ALOHA JPEG publisher is available for inspection.

Fresh GitHub API HEAD checks:

| Driver PR | HEAD | Source findings |
| --- | --- | --- |
| #382 | e1e5959e34992a1a08b69a96cdbbded369e04127 | camera_live.py uses the single CameraSession path, no capture_session_id contract |
| #395 | ef2b3d79fa71d5600da3c56c56f2e1a8501ffc53 | same legacy color capture interface; two arm bindings do not prove independent dual acquisition |
| #402 | 71c5dbd01f30b03537e234cee7bfc4827a3a89fc | inherits the legacy camera path; teaching does not establish a replacement |
| #588 | a77be93dd07c48f531f0a561e1029f9b613a9a94 | ThreeViewLive subscribes to /aloha_lab/camera/{front,left,right}/jpeg and publisher.publish(message) preserves the original message |
| #598 | 011e2679c623083ad188d520d0c7b3d3304a8958 | RealSense/ROS depth acquisition; not evidence of the missing ALOHA RGB source |

Evidence endpoints: https://api.github.com/repos/4paradigm/phanthymotus-driver/pulls/{number}
and /pulls/{number}/files; #588 source is pinned at
https://github.com/OCEAN12138-ocean/phanthymotus-driver/blob/a77be93dd07c48f531f0a561e1029f9b613a9a94/agilex/piper/three_view_card.py
The #588 issue comments include the latest review identifying its live-relay /
capture-description mismatch. Neither #580 nor #588 comments inspected contain
a team declaration linking #588 to replacement of #580.

GitHub code search for the exact /aloha_lab/camera string returned zero indexed
results. Full, non-truncated recursive trees of upstream Driver main and the
pinned #588 fork identified no named ALOHA acquisition/bridge source (only the
three-view relay/workcell/tests in the fork). PR search for PiPER cameras and
ALOHA found #588 and #622; #622 describes joint leader/follower monitoring,
not camera acquisition. These bounded searches do not prove absence in private,
unindexed, external or differently named code.

Interface gap: CompressedImage contains JPEG and Header, but a normal optical
frame_id and timestamp cannot establish camera/device identity, worker-open
session, sequence or timestamp_source. #588 does not generate these, correctly
leaving the acquisition contract to its publisher. Existing motus.capture/1 tags
can already pass unchanged through the relay and VOP. Plain headers must fail
capture preflight; do not generate rig candidates from topic names or relabel
old images. No metadata card, motion edit or #580 merge is needed.

Main-repo preflight now revokes older matched evidence immediately when RGB/VOP
claim one capture tag with different timestamps. timestamp_source is part of
the pinned binding, preventing a clock change from reusing earlier evidence.
Regressions cover these failures, recovery with a fresh exact pair, and ordinary
ALOHA optical headers remaining insufficient. Relevant offline tests: 91 passed
(capture_preflight, vop_plugin, cross_view_object_consistency). The VOP tests use
a fake inference model; this does not validate GPU inference.

Local independent-process DDS: existing cross_view_dds_process_probe.py ran in
motus-local-amd64:dev (x86_64, ROS Humble), network none, all capabilities dropped,
no hardware mounts, ROS_LOCALHOST_ONLY=1, domain 137. Subscriber: publishers=1,
received=1; publisher exited normally. Input was diagnostic JSON, not camera
JPEG, not four-topic preflight, not field communications or VOP acceptance.
Native WSL had no rclpy; the existing local container supplied ROS.

Field work remains: identify and inspect the deployed upstream JPEG publisher,
verify physical device bindings, atomic payload/header ownership, session change
on reopen, sequence and clock semantics, then run four real RGB/VOP topics through
preflight and validate actual inference, dropout/replug and timing/calibration.
No SSH, deployment, CAN access or robot action was performed.

## Connected field investigation, 2026-12-02

Read-only SSH succeeded. Host is Ubuntu 22.04.5 x86_64 / RTX4060 8GiB,
NVIDIA driver 570.195.03, not Jetson. Existing Core is the #424 site image;
it was not changed. No running Perception container found. No site writes,
robot actions, service restarts, canvas edits or camera opens were performed.

Actual sources are RealSense ROS 4.56.4 camera_f/l/r, domain222,
ROS_LOCALHOST_ONLY=1. Read-only device_info tied actual RealSense serials
(front 262522073030, left 262322074813, right 262522071522) to firmware_update_id
343223027043 / 343223024762 / 343323021103 respectively. USB by-id uses the
latter namespace; this explains apparently different serials without guessing
physical bindings. No operator lens-cover identity check was performed.
A separate eight-second subscriber observed all three real JPEG streams,
one publisher each, at least three samples each, age about 36–41 ms. Original
headers camera_{f,l,r}_color_optical_frame lack motus.capture/1 provenance.
This proves only native acquisition -> independent subscriber communication.

Domain42 Core and Driver use rmw_fastrtps_cpp and loopback UDP DDS profile.
No ALOHA JPEG topics or active camera_cards.py/camera_reader.py bridge found.
The external bridge source exists under integrations/agilex_lab on the host;
reader subscribes to domain222, camera_cards forwards original headers into
/aloha_lab/camera/{front,left,right}/jpeg when running and enabled. Neither
that source nor RealSense source has Git metadata. Exact PR replacing #580
remains unproven; do not identify it from a relay title or image labels.

Latest API HEADs: main #426 738058be85e5c6eba7d3349df65b1cb4ab507941;
Driver #580 8242cffab75ec78a1b62ba4569e3ff4f71888d65;
#588 8593b80389a976e558d187bdde8219f9b9527ce5;
#598 9cafafc29d9ee7d8d4fa286733d59f42728d9fc4;
#622 36340ccd14f0f4220a3dbd9630e41cf109fa814d. Updated #588 still forwards
publisher.publish(message); it cannot generate upstream acquisition identity.

A local opt-in, exact-source-hash-pinned RealSense acquisition patch is pushed
to the personal Driver codex/piper-426-compat branch at d8aab2f5 (preceded by
bec62853). Review agilex/piper/deploy/pr426_realsense_capture/README.md for
source hashes, physical binding evidence, exact backup/build-only commands,
resource impact, boundaries and rollback. It records provenance in the raw
sensor callback and retires it at sensor close, rather than inventing it in
the JPEG relay. timestamp_source is host_read, not exposure. device_id is
fixed-width ASCII-hex encoding of the device-reported serial, not path hash.
Default behavior remains disabled unless MOTUS_CAPTURE_V1=1.

This round: existing main preflight/VOP/consistency regressions rerun: 91 passed.
Native C++ lifecycle helper compiled with C++14 -Wall -Wextra -Werror and passed;
exact-source application and changed-source refusal passed; emitted native tag
accepted by this repository's capture_identity. Full ROS/RealSense build remains
unverified: local Docker unavailable, WSL access denied. Driver Python camera
suite cannot collect on Windows (missing POSIX fcntl). Site build writes require
this round's confirmation. No VOP real inference, four-topic preflight, Core /
Monitor transport, camera interruption/reopen or retired-session field rejection
has passed. No rig_json generated, fake calibration/depth supplied, or official
PR updated/commented. Test deployment is not yet prepared; next proposal is a
private native source-copy build, with no services/images/config/canvas replaced.

## Native build and merged #588 real path, 2026-12-03

User authorized independent field backup/build and later explicitly authorized
right-camera-only acquisition for at most60 seconds; also permits later #424
integration changes. No #424 changes were necessary or made; #392 untouched.

#588 is now merged, final HEAD e7fc129d6e198a1fb792b5e2a74b1ca458483822,
merge363a9baa450d16bb19bd3ad816cf128396ae91dd. Its final configuration explicitly
supports source_domain=robot with RealSense JPEG inputs in domain222; it does not
require the inactive ALOHA bridge. Installed relay hash equals final PR source.

The native source-copy build exposed and fixed an actual Humble Time.to_msg()
API error. Corrected implicit assignment compiled successfully: two RealSense
packages finished27.5s, librealsense2_camera.so built. Native lifecycle helper
passed and #588 final six hardware-free unittest contracts passed. Backups and
build outputs are confined to the approved /home/agilex/pr426-{backup,build}-20261202.
Unreadable TLS key excluded and recorded; this is not a consistent Core/canvas
backup. Original source/services/DDS/images remain unchanged.

Right device was unoccupied and original right source process absent. A48-second
bounded patched RGB-only source (plus4s stop grace), serial262522071522,
namespace/pr426_capture, supplied actual ThreeViewLive in a separate process,
using robot222/core42 and independent /pr426_validation output topics. A separate
host observer received front416,left420,right210 frames. Six sampled frames per
view matched original JPEG SHA256 + frame_id + stamp_ns exactly. Real right
capture headers parsed successfully with this repository's capture_identity:
realsense_262522071522, host_read, actual optical frame, session and sequence.
Front/left still have legacy optical headers. Sensor close and device release
verified; relay/observer exited; no editing lease, canvas or motion operations.

This establishes native acquisition -> JPEG -> actual merged588 -> independent
observer for the right provenance-bearing camera, with three real RGB views.
It does NOT establish two provenance-complete cameras, VOP inference, Core/Monitor,
reopen, stale-session hardware rejection or geometry/depth correctness. No rig
candidate generated. Another camera's owner/outage window and exact restore plan
remain necessary before two-camera source deployment. Right-only approval must
not be reused to stop front/left.

Driver personal compat branch commit2e50903d contains the Humble fix and full
FIELD_20261203.md / FIELD_20261203.json evidence in
agilex/piper/deploy/pr426_realsense_capture. #580's exact replacement PR remains
unproven; confirmed deployed588 is a relay and RealSense4.56.4 is acquisition.


## Physical labels, right-source stop cause and requested live Card, 2026-12-03

Follow-up evidence is in docs/field-three-camera-audit-20261203.md and its JSON.
User label photos now confirm top/front262522073030, left262322074813,
right262522071522. Right standalone PID193829 logged SIGINT and clean closure
at2026-12-02 18:19:45+08:00; signal sender remains unknown. Ordinary front/left
headers are still generated by the unpatched4.56.4 source. Core's saved MCP
registrations were stale, not live publishers. User subsequently explicitly
requested #588 startup, then a Card opening the right device. The sensor-only
existing #588 endpoint and isolated patched right source are now running;
no full arm Driver, motion or original source service was started/restarted.
Right source/output each delivered120 frames in8s,18 exact matches, fresh
session after owned-source reopen. The existing #588 registration alone was
backed up/refreshed; right JPEG reached Core Monitor WebSocket. No canvas edit
lease acquired. This is image transport evidence, not VOP/#426 acceptance.
Stop only the added owned service using its recorded stop.py command; no
existing source/config/image/layout restoration is required.
