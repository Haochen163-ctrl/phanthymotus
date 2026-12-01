# PR424 + PR392 integration — 2026-12-01

Software integration only; no SSH, robot, development board, deployment, action, official PR mutation or external messages. Existing driver dirty tree and all original worktrees were preserved. Main worktree remains on codex/piper-426-compat; #426 is excluded. No AGENTS.md found in main repository recursive search; CONTRIBUTING.md followed.

## Provenance
- Fetched main: 9681cf4cf216c1b74afadce8e47229e2a3fa6cdb.
- Official PR424 HEAD rechecked: e91ba0511be1dd193c0438ea640bcc2f4de32659; latest review reports no issues.
- Official PR392 HEAD rechecked: d4e22d081ac8b0d39f54391c12f69f62b4cac434; latest review reports no issues after earlier load starvation findings.
- Feature source PR424: 670f33cfccfc9a49b7815d62ff6a71f22e53d8ab (complete sequence 5af0bdf,126866a,670f33c).
- Feature source PR392: d8aacc8a43503643a20be03f169219d0d2c93595 (complete sequence 4949aff,88704cc,6002b46,d8aacc8).
- Final tested production source: 76827c1b02a9bd086260c74353d43432d412920b; later delivery commit adds only this validation directory.
- Delivery branch: codex/integrate-424-392-20261201 on Haochen163-ctrl/phanthymotus.

The full deltas were inspected before cherry-picking. Main has neither feature. The shared camera.js conflict preserves PNG MIME selection in the non-Monitor path and JPEG single-inflight/latest-pending load lifecycle. No separate feature correction was needed; existing independent feature branches were preserved. Conflict markers accidentally staged during an initial failed encoding operation were removed before any validation; final tree is checked. Historical validation/pr424 and tools/pr392 evidence is inherited history, NOT this integration evidence. #425 video is not used.

## Actual validation
Windows PowerShell, Windows Node, Python miniconda + existing isolated .testdeps Playwright, headless Edge. WSL Ubuntu-22.04 Docker image motus-local-amd64:dev, ROS Humble, /venv Python. Container integration-424-392, internal network integration-424-392-net, domain 194, ROS_LOCALHOST_ONLY=1, fresh copied /work resource data, loopback forward 18440. Existing containers were untouched.

browser.py uses the real / entry, enters a test-only local access token in the actual login screen, saves a software-only layout through real APIs and clicks the application's Monitor toggle. No minimal HTML harness, script replacement, backend interception or mocked ROS. Independent publisher.py process uses actual sensor_msgs/CompressedImage and std_msgs/String. PNG/JPEG files are generated SOFTWARE TEST INPUT, not camera captures. Public CDN application dependencies remain required; data path is local.

- browser.json and stale.png/recovered.png: login, normal Monitor navigation, PNG actual ROS/Core/WS display, JPEG waiting >10s before first frame, stopped >10s retaining last frame, corrupt frames >10s not renewing freshness, recovery, PNG coexistence, parent replacement and omitted-field retention, depth canvas pixels, full refresh; no page errors.
- lifecycle.py/json: real application reconnect and navigation deactivation, closed bus sockets and zero remaining Blob URLs. Initial test helper used a nonexistent canvas toggle selector; corrected to actual configure mode, no production change.
- Node focused camera-load, monitor-stale, monitor-replacement, monitor-formats: 13 passed. Covers delayed load queue, error, teardown, saved late callback, old connection, independent cards, empty/meta/nonframes, same-topic replacement.
- Full frontend: 265 pass / 36 fail; identical failure names against latest main in same CRLF environment (252 pass / 36 fail). comparison.txt and frontend.log/baseline-crlf.log. No assertions changed. Original archived LF baseline also has 36 failures because source-extraction regex behavior differs across mixed newline source files; no blanket claim all failures fixed by LF.
- ROS/Core focused regression: 34 passed (core-tests.log). Tests: test_ros2_bridge_formats, test_ros2_bridge_spin_exit, test_topic_collision, test_detail_panel_reconnect, test_detail_panel_stale_notice, test_config_topic_refresh. PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 avoids existing image plugin incompatibility. Full Core not rerun without relevant reason; prior feature full-suite baseline failures remain disclosed in tools/pr392/README.md and logs.
- git diff --check passed.

## Reproduction
From D:/phanthymotus-driver/.worktrees/core-integration-424-392 (requires existing local image and WSL/Edge dependencies):

```powershell
wsl -d Ubuntu-22.04 -- bash /mnt/d/phanthymotus-driver/.worktrees/core-integration-424-392/validation/integration/start.sh
wsl -d Ubuntu-22.04 -- docker exec -d integration-424-392 bash -lc 'source /opt/ros/humble/setup.bash; source /ros_ws/install/setup.bash; /venv/bin/python /source/validation/integration/publisher.py > /tmp/publisher.log 2>&1'
# Keep in separate terminal:
wsl -d Ubuntu-22.04 -- python3 /mnt/d/phanthymotus-driver/.worktrees/core-integration-424-392/validation/integration/forward.py
$env:PYTHONPATH='D:/phanthymotus-driver/.worktrees/main-pr424/.testdeps'
python validation/integration/browser.py
python validation/integration/lifecycle.py
node --test 'agent-core/web/js/*.test.mjs'
# Stop only the forward process with Ctrl+C, then:
wsl -d Ubuntu-22.04 -- docker rm -f integration-424-392
wsl -d Ubuntu-22.04 -- docker network rm integration-424-392-net
```

## Limits
No target hardware or sustained runtime acceptance. Need target producer MIME/encoding/rate and actual camera tests, ARM decode CPU/memory and long-run resource behavior, target network disconnect/QoS/reconnect behavior. Same-topic replacement, queued callback races, metadata/empty-message freshness and timers have deterministic Node coverage; not every race was injected through real ROS/browser. Browser heartbeat-only pause and bad binary frame checks are actual integration coverage. Other renderers have full frontend regression and depth browser check, not exhaustive live data coverage. Independent features remain reviewable at source branches; integration compatibility is supported within these stated software checks.

Prior full Core baseline disclosure: PR392 complete snapshots had 1766 passed with 4 failing subtests; main 1765 passed with 5 failures, sequential rechecks reproduced the four shared registration subtest failures. See inherited tools/pr392 logs for exact names. These historical runs are not claimed as new integration runs.

Remote feature refs verified using git ls-remote: pr424-software-validation=670f33cfccfc9a49b7815d62ff6a71f22e53d8ab and monitor-jpeg-392=d8aacc8a43503643a20be03f169219d0d2c93595. Initial Fork fetch/read attempts failed due to connection resets; subsequent push and ls-remote succeeded.
