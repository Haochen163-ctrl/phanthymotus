# Bounded full-Core benchmark audit — 2026-12-02

Software only. No official PR update, deployment, merge, robot/development-board access, SSH or external messages. Original active worktrees and feature branches preserved. This report supersedes the earlier requirement to hold validation closeout solely because a full-suite comparison had not yet been performed.

## Historical failure: what is established
The preserved [original main log](https://github.com/Haochen163-ctrl/phanthymotus/blob/d8aacc8a43503643a20be03f169219d0d2c93595/tools/pr392/pytest-main-complete.log) records `tests/test_benchmark_runner.py::test_repeats_each_get_their_own_seed`, line 510. Seed assertion `[10,11,12]` already passed. The next assertion reads `get_run(run.run_id)['score_stdev'] is not None or len({c['score']['total'] for c in run.cases}) == 1`; indexing None raised TypeError. Thus the failure is a missing lookup result, not a proven incorrect seed or score.

Preserved [historical reproduction record](https://github.com/Haochen163-ctrl/phanthymotus/blob/d8aacc8a43503643a20be03f169219d0d2c93595/tools/pr392/README.md) specifies complete repository archives, same local amd64 image, Python3.10, explicit asyncio plugin, command `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONPATH=src python3 -m pytest -p pytest_asyncio.plugin tests -q`. Stack paths identify main working copy `/tmp/pr392/main-repo/agent-core`; final snapshot logs show 1765 passed plus five failures (four registration subtests and the benchmark lookup). The historical report describes separate DB_PATH values but does not preserve the exact failing invocation's environment or actual SQLite path. The example check.db command is a reproduction example, not proof of the failing run's path. Do not invent that value.

Historical output was quiet-mode and preserves no exact node-by-node order, database snapshot or SQL trace. Default collection can be reconstructed from the same commit, not authenticated as the exact historical order. This round records actual full order in JUnit XML and *-order.txt. Adjacent tests in current main order: `test_the_run_records_when_the_user_spoke_and_when_it_interrupted`, `test_a_legacy_case_that_still_carries_a_map_is_honoured`, `test_the_score_is_stored_with_the_run`, target seed test, then `test_the_background_route_is_closed_until_control_starts`. Historical log also contains pending asynchronous teardown warnings at process exit; these do not prove causation of the earlier missing lookup.

## Controlled full-suite reproduction
Fixed main: 9681cf4cf216c1b74afadce8e47229e2a3fa6cdb. Latest combined source including retained test corrections: f4ca1dd2c1d959cd9e90e953fbfb416f9f499e88. Full repository git archives extracted on container Linux storage, not partial agent-core copies. Dedicated container `benchmark-audit-424-392`, same image `motus-local-amd64:dev` (cc7c278ff4df), Python3.10.12. All 73 historical pinned packages match exactly (`dependency-comparison.json`); extra ROS/system image packages are captured in environment.txt. No ROS publishers or Core server run in this audit container. Both sides run serially in the same container with the same dependencies and plugin settings. Each execution has a fresh temporary source directory and unique DB_PATH. No shared production DB, port or configuration.

Command is the historical full `tests -q` command with only `--junitxml` added to retain order/results. run.py records complete argv, cwd, exit status, duration and DB_PATH in results.json. Some test modules set or monkeypatch DB_PATH internally; supplying an independent environment DB_PATH does not promise every test uses that one file. No database or timing instrumentation modifies the tests in this round.

Scope is exactly one initial pair and one additional pair in reverse order, then stop. No selection, skip, assertion relaxation, added sleeps or retries inside tests. No further full repeats are scheduled.

| Round | main | latest combined |
|---|---|---|
| Initial main -> combined | 1766 passed; 4 registration subtests failed; 35 subtests passed | 1769 passed; 39 subtests passed; 0 failed |
| Additional combined -> main | 1766 passed; 4 registration subtests failed; 35 subtests passed | 1769 passed; 39 subtests passed; 0 failed |

Main's four failures are the already diagnosed stale direct-registration assertions. They remain unmodified on fixed main so the baseline stays authentic. The combined version contains the shared-registry test correction; three added PNG parameter cases account for the difference in passed tests. All four full logs and JUnit are retained, including any warnings. The target benchmark test passes on both revisions in both full pairs.

## Inspection and bounded conclusion
`source-comparison.json` proves benchmark_runner.py, benchmark_store.py, config.py and the benchmark runner test are byte-identical across main, both original feature sources and tested combined source. PNG's only backend production change is adding image/png to the compressed-image resolver; JPEG product changes are browser Monitor/CameraRenderer lifecycle. None alters benchmark persistence/cleanup.

Inspection shows create_run explicitly commits its insert; delete_run deletes cases and parent and commits. get_run returns None when SELECT finds no row. Runner test `run_once` awaits `_drive` through asyncio.run before asserting, so its assertion is not merely forgetting to await the top-level run. Test cleanup deletes benchmark rows, test modules share imported config state, and ConfigDB selects a thread-local connection keyed by mutable DB_PATH. Deletion by another test/task, looking at another database, transaction interactions or lingering async work are plausible investigation directions, not demonstrated historical causes. Since the failure did not reproduce, no causal preceding-test minimization is possible; arbitrarily bisecting passing runs would not explain the historical incident.

**历史失败、本轮未复现、根因未知。** It is not proven real persistent data loss, and it is not proven merely test isolation or waiting. No benchmark production fix is claimed. Identical relevant source, exact pinned dependencies, fresh separate DBs and passing full suites provide evidence against introduction/aggravation by #424/#392, but cannot exclude intermittent test-order or concurrency effects. No evidence currently establishes this historical failure as a blocker to the two image/Monitor features. Treat it as a tracked baseline uncertainty; if seen again, retain actual sqlite path, SQL transaction/delete traces and outstanding task stacks before cleanup, then minimize the reproducing preceding tests. No unrelated benchmark redesign in these PRs.

## Product vs test commits and independent review
[Shared test-only correction af18061](https://github.com/Haochen163-ctrl/phanthymotus/commit/af180610546de4e0e2c4d68348fc2a39d63ce183) changes only three JS test source readers and the Python renderer registration test. It does not repair benchmark persistence or alter products.

- [Independent PR424 audited source](https://github.com/Haochen163-ctrl/phanthymotus/commit/375d52b5f92f7dfbaece07d6a83cdd91495ed85c), branch codex/pr424-audited: product source 670f33c plus cherry-picked test-only correction 375d52b. PNG/field replacement changes remain independent.
- [Independent PR392 audited source](https://github.com/Haochen163-ctrl/phanthymotus/commit/85f8e1cec1bf92e6d31dcef34febf973f74ef17a), branch codex/pr392-audited: product source d8aacc8 plus cherry-picked test-only correction 85f8e1c. JPEG stale/lifecycle changes remain independent.
- [Tested combination f4ca1dd](https://github.com/Haochen163-ctrl/phanthymotus/commit/f4ca1dd2c1d959cd9e90e953fbfb416f9f499e88) contains both complete feature sequences, integration conflict resolution 76827c1, and common correction af18061. This report branch descends from it and adds only evidence. branches.json verifies original product ancestry and identical common test files in both audited feature branches and combination. Original active feature branches remain untouched. No new product change was warranted this round.

[Previous real-chain race evidence](https://github.com/Haochen163-ctrl/phanthymotus/blob/f4ca1dd2c1d959cd9e90e953fbfb416f9f499e88/validation/audit/race.json) remains applicable because product source is unchanged; not rerun without relevant change. Real camera, hardware, sustained operation and ARM performance remain outside scope.

## Reproduction and publication
run.py reads main.tar/integration.tar created with `git archive` of the exact refs above. Start dedicated image/container with this repository mounted /audit; install the exact 73-version list at the historical environment.txt link, then `python3 /audit/validation/benchmark-audit/run.py`, followed once by `python3 /audit/validation/benchmark-audit/run.py repeat`. Each creates fresh temporary databases. Archive files are ignored, source refs fixed. Remove only the task-owned container on completion. No sleeps or test thresholds were altered. Logs are reviewed for real credentials/private keys; any sanitization is documented in publication.json. Report hyperlinks use personal Fork fixed commits; evidence paths in shell examples are reproduction paths, not inaccessible local hyperlinks.

Exact setup (run in WSL from the repository directory; container must not already exist):

```bash
git archive --output=validation/benchmark-audit/main.tar 9681cf4cf216c1b74afadce8e47229e2a3fa6cdb
git archive --output=validation/benchmark-audit/integration.tar f4ca1dd2c1d959cd9e90e953fbfb416f9f499e88
docker run -d --name benchmark-audit-424-392 --network bridge -v "$PWD:/audit" --entrypoint bash motus-local-amd64:dev -lc 'sleep infinity'
docker exec benchmark-audit-424-392 python3 -m pip install -r /audit/tools/pr392/environment.txt
docker exec benchmark-audit-424-392 python3 /audit/validation/benchmark-audit/run.py
docker exec benchmark-audit-424-392 python3 /audit/validation/benchmark-audit/run.py repeat
docker rm -f benchmark-audit-424-392
```

The index mirror was used for package download speed only; installed package versions were verified, not inferred from requirements.

## Commit-fixed evidence links

- [results.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/results.json)
- [repeat-results.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/repeat-results.json)
- [main-full.log](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/main-full.log)
- [integration-full.log](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/integration-full.log)
- [repeat-main-full.log](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/repeat-main-full.log)
- [repeat-integration-full.log](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/repeat-integration-full.log)
- [target-results.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/target-results.json)
- [main-order.txt](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/main-order.txt)
- [dependency-comparison.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/dependency-comparison.json)
- [source-comparison.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/source-comparison.json)
- [branches.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/branches.json)
- [publication.json](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/publication.json)
- [run.py](https://github.com/Haochen163-ctrl/phanthymotus/blob/a8c6968b0582daf5f206c5d0a1ed5a2060c48b04/validation/benchmark-audit/run.py)
