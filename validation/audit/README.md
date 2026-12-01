# Failure and coverage audit — 2026-12-01

Delivery acceptance remains paused. No official PR actions, deployment, merge, robot access or SSH. Audit branch: codex/validation-audit-424-392. Original worktrees and feature branches untouched. Inherited repository CONTRIBUTING.md applies; original inspection found no AGENTS.md. New changes are test infrastructure corrections, not feature behavior changes.

## Fixed references and environment
main 9681cf4cf216c1b74afadce8e47229e2a3fa6cdb; PR424 670f33cfccfc9a49b7815d62ff6a71f22e53d8ab; PR392 d8aacc8a43503643a20be03f169219d0d2c93595; integration b598453b5ea281858b63ae49c63195e6be47a49e. Each is a full git archive in its own snapshot, not an active worktree. Windows Node version/OS in environment.txt. Snapshot JS checkout CRLF simulated identically. Node tests use explicit file lists. Original integration run started before snapshot extraction finished and accidentally discovered other tests; that invalid log was replaced with the completed explicit-file run. Other final logs are complete snapshot runs.

Docker motus-local-amd64:dev in dedicated audit-424-392. Core uses Python 3.10 /venv, pytest 9.2.0, pytest-asyncio 1.5.0, PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 with asyncio explicitly enabled. Per-version DB_PATH avoids shared test database. Initial commands before plugin installation failed at collection; final *-core.log and *-registration.log supersede those attempts. Exact environment captured in core-environment.txt. Installing dependencies affected only dedicated container. Full legacy suite was not rerun this round; historical logs remain inherited evidence.

## Failure inventory and causal evidence
failure-catalog.md records all 36 frontend failures for each original snapshot, exact test location, error and complete stack. *-original-test.txt preserve each original test definition and assertions. Errors occur in VM fixture setup BEFORE behavioral assertions: _clearCanvas undefined (13 cases), _refreshConfiguredTopics and related extracted functions undefined (14 cases), startup modal extracted helpers undefined (9 cases). See catalog for exact per-case errors; behavioral assertions are not claimed to have failed.

Root cause is LF-only function boundary extraction (`indexOf('\n}\n')`) on CRLF canvas source. This yields incomplete source and missing VM functions. Evidence exceeds name matching: source-hashes.json proves identical canvas.js across all four revisions; same-environment four-version reproduction; changing ONLY canvas source line endings in temporary snapshots with assertions untouched yields:

| Version | Original CRLF pass/fail | Canvas source LF pass/fail |
|---|---|---|
| main |252/36|288/0|
| PR424 |255/36|291/0|
| PR392 |262/36|298/0|
| integration |265/36|301/0|

Fix: normalize CRLF on source read in canvas-clear.test.mjs, config-topic-refresh.test.mjs, startup-progress.test.mjs. No production code, expectations, timeouts, skips or assertions changed. Fixed integration full Node: 301 pass, 0 fail. This removes a validation blocker for configuration/topic provenance and lifecycle adjacent behavior rather than exempting failures. No evidence either feature introduces or worsens this fixture defect.

Core inventory: each of two methods fails for detail-panel.js and monitor-dashboard.js: test_every_view_imports_and_lists_it asserts direct control.js import and local array membership; test_it_is_tried_before_the_catch_all_renderers calls names.index('ControlRenderer') on a missing local array. Exact assertions, full error source and stacks are in each *-core.log and *-registration.log. These views now use shared registry; unchanged registry/control hashes across all four plus source inspection and consumers' RENDERERS.find demonstrate a stale test model, not missing Control routing. Corrected test resolves effective registry only when actual consumer imports it and calls find; it STILL requires Control import, membership and ordering before catch-all renderers. Direct dashboard list remains checked. Four original versions: 47 pass, 4 failing subtests, 2 passing subtests. Fixed: 47 pass, 6 passing subtests, 0 fail. Relevant to Monitor renderer coverage, so fixed as independent test correction.

Historical fifth Core failure: test_benchmark_runner.py::test_repeats_each_get_their_own_seed, line 510; get_run(run.run_id) returned None, then indexing score_stdev raised TypeError. The seed list assertion passed. Original full-suite stack and context remain tools/pr392/pytest-main-complete.log. All four current file-level runs pass the entire benchmark runner file, with distinct DB_PATH and same dependencies. benchmark_runner.py and its tests are byte-identical across four revisions (source-hashes.json). This supports no direct feature code change to the failing path, but DOES NOT establish why the earlier full-suite row vanished. Shared-state/order interaction is a hypothesis, not a proven root cause. No assertion weakened and no production benchmark repair attempted.

## Coverage gap addressed
race.py runs actual full app login/navigation with real software ROS publisher -> Core -> WebSocket -> JPEG renderer. A Playwright test-only module export exposes existing private card creation; no production code is changed. Browser clone src assignment is held deterministically after a real ROS frame arrives. The actual same-topic replacement function executes while old decode is pending; saved old load AND error callbacks are invoked afterward. It verifies successor identity and exactly one Monitor card (Canvas ports share data-topic and must not be counted), old socket closing, successor decoding subsequent real JPEG, and all bus sockets/Blob URLs released after normal Configure navigation. race.json passed. This is instrumented real-chain integration, not uninstrumented native decode timing or hardware validation. No arbitrary sleeps added. First helper attempts omitted fresh layout/JPEG start prerequisites or selected PNG (which does not use this callback); corrected prerequisites/selector, unchanged behavioral assertions. Setup uses real layout APIs. PNG normal-path evidence remains prior integration/browser.json; race targets shared renderer JPEG async branch.

## Reproduction
From repository root:

```
python validation/audit/reproduce.py
node --test agent-core/web/js/*.test.mjs
```

Dedicated audit container with this repo mounted /audit and fixed dependencies:

```
docker run -d --name audit-424-392 --network bridge -v /mnt/d/phanthymotus-driver/.worktrees/core-integration-424-392:/audit --entrypoint bash motus-local-amd64:dev -lc 'sleep infinity'
# Install pytest==9.2.0, pytest-asyncio==1.5.0 into dedicated container; image /venv contains Core dependencies.
docker exec audit-424-392 bash /audit/validation/audit/core.sh
```

Race environment: use validation/integration/start.sh and forward.py as documented there, independent publisher process; set `/tmp/jpeg-mode` to `start` inside integration-424-392, then with Playwright available run `python validation/audit/race.py`. Test itself creates layout with actual APIs. Cleanup only audit-424-392, integration-424-392, integration-424-392-net and this run's forward process.

## Delivery impact and remaining blocker
The 36 frontend and four registration failures are resolved by test-only corrections; no feature-induced/worsened production defect was found in these checks. PNG/JPEG/Monitor/field replacement coverage is restored and actual callback replacement coverage added. Existing two feature branches remain independently reviewable; audit fixes can be reviewed as separate infrastructure commit.

BLOCKED for an unconditional validation-closeout claim: historical full-suite benchmark missing-row failure remains causally unresolved. Current focused passes and unchanged source are not a waiver. Need reproduce full-suite order with database mutation tracing or prove the prior environment shared its database with concurrent tests/processes, then classify/fix. This audit does NOT claim all historical Core failures explained. Target hardware, real camera, ARM performance and sustained operation remain outside this software-only round. Personal Fork push is evidence publication only, not release acceptance.
