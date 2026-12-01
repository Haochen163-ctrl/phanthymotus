# Per-test original failures

Original test definitions and all assertions: *-original-test.txt. Fixtures fail before behavioral assertions; stack locations identify the failing setup expression. Environment: environment.txt. Reproduction: reproduce.py.

## main — 108 - cancel leaves the shared layout untouched and does not claim the edit lock
  ---
  duration_ms: 4.5195
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:58:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:59:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## main — 109 - clear saves one empty layout, removes all cards and stops browser sources
  ---
  duration_ms: 1.9459
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:67:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:68:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 110 - unknown or running project state refuses to clear before confirmation
  ---
  duration_ms: 1.7679
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:85:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:87:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 111 - another editor prevents deletion
  ---
  duration_ms: 1.4281
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:96:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:97:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 112 - a failed layout write keeps the cards visible and reports an uncertain result
  ---
  duration_ms: 1.1877
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:111:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 113 - clear waits for a previous autosave before writing the empty layout
  ---
  duration_ms: 1.205
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:122:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 114 - a project that starts during clear preparation prevents the layout write
  ---
  duration_ms: 1.2992
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:142:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:143:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 115 - a write that times out but did land is reported as cleared and stops browser sources
  ---
  duration_ms: 2.8837
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:151:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:152:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 116 - a 403 reloads once and says the edit lock was lost, not the network
  ---
  duration_ms: 1.7539
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:166:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 117 - a pending autosave is flushed, not dropped, when the clear is then aborted
  ---
  duration_ms: 1.4664
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:178:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:179:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 118 - saves attempted during the clear are replayed once it ends
  ---
  duration_ms: 1.2662
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:188:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 119 - a reload during the clear wait aborts instead of wiping the new layout
  ---
  duration_ms: 1.4969
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:202:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:203:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 120 - the clear button is disabled while read-only or running
  ---
  duration_ms: 1.1281
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\canvas-clear.test.mjs:211:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/canvas-clear.test.mjs:214:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 125 - configuration update refetches every matching instance, updates ports and saves topics
  ---
  duration_ms: 7.2759
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:106:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## main — 126 - older in-flight info cannot overwrite a post-config refresh
  ---
  duration_ms: 3.3166
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:125:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 127 - failed info refresh preserves previously verified topics and names
  ---
  duration_ms: 3.9826
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:138:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:141:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 128 - state-only info preserves output bindings without marking static topics as verified
  ---
  duration_ms: 3.2707
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:147:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:150:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 129 - metadata poll cannot undo config-dependent info topics or downstream bindings
  ---
  duration_ms: 5.0871
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:164:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 130 - explicit empty outputs clear bindings and stay empty through metadata polling
  ---
  duration_ms: 3.4236
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:178:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 131 - unverified static declarations still follow the metadata poll
  ---
  duration_ms: 3.1239
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:186:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 132 - state-only info allows a successful retry for the same input without force
  ---
  duration_ms: 2.7254
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:197:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:200:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 133 - actual renderer removes ports for an explicit empty output and updates format-only geometry
  ---
  duration_ms: 4.268
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:220:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:221:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 134 - explicit empty outputs survive save/reload with state-only info
  ---
  duration_ms: 3.0813
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 135 - explicit empty outputs survive save/reload with offline driver
  ---
  duration_ms: 4.0294
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 136 - format-only outputs remain authoritative when metadata forces a card rebuild
  ---
  duration_ms: 3.2192
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:255:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:256:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 137 - legacy empty layouts without provenance still initialize from static declarations
  ---
  duration_ms: 3.6938
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:264:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:266:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 138 - restored processors revalidate saved output provenance once per page
  ---
  duration_ms: 3.7946
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\config-topic-refresh.test.mjs:274:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/config-topic-refresh.test.mjs:278:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 237 - same-tool rows derive distinct names from output topics without device configuration
  ---
  duration_ms: 2.4004
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:93:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:100:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 238 - topic-based naming works for other tools and skips shared outputs
  ---
  duration_ms: 1.4811
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:104:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 239 - missing or indistinguishable output names fall back to card IDs
  ---
  duration_ms: 1.2488
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:111:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 240 - topic-derived names cannot collide with another instance ID
  ---
  duration_ms: 1.1425
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:119:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:120:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 241 - topic names are text rather than HTML
  ---
  duration_ms: 1.9403
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:126:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:127:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 242 - single-instance cards keep the existing tool name
  ---
  duration_ms: 3.4567
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:133:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:134:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 247 - an open modal follows live topic swaps without resetting instance status
  ---
  duration_ms: 1.7267
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:179:17)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## main — 248 - multi-output instance prefixes are generic and do not require camera channel names
  ---
  duration_ms: 1.4881
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:191:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:192:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## main — 249 - a shared multi-output prefix is insufficient to distinguish instances
  ---
  duration_ms: 1.6923
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\main\\agent-core\\web\\js\\startup-progress.test.mjs:198:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/main/agent-core/web/js/startup-progress.test.mjs:199:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 108 - cancel leaves the shared layout untouched and does not claim the edit lock
  ---
  duration_ms: 3.4257
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:58:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:59:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## pr424 — 109 - clear saves one empty layout, removes all cards and stops browser sources
  ---
  duration_ms: 1.3509
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:67:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:68:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 110 - unknown or running project state refuses to clear before confirmation
  ---
  duration_ms: 1.4979
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:85:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:87:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 111 - another editor prevents deletion
  ---
  duration_ms: 1.2306
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:96:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:97:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 112 - a failed layout write keeps the cards visible and reports an uncertain result
  ---
  duration_ms: 1.0273
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:111:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 113 - clear waits for a previous autosave before writing the empty layout
  ---
  duration_ms: 1.601
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:122:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 114 - a project that starts during clear preparation prevents the layout write
  ---
  duration_ms: 1.261
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:142:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:143:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 115 - a write that times out but did land is reported as cleared and stops browser sources
  ---
  duration_ms: 3.1121
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:151:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:152:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 116 - a 403 reloads once and says the edit lock was lost, not the network
  ---
  duration_ms: 2.2431
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:166:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 117 - a pending autosave is flushed, not dropped, when the clear is then aborted
  ---
  duration_ms: 1.7497
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:178:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:179:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 118 - saves attempted during the clear are replayed once it ends
  ---
  duration_ms: 1.2342
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:188:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 119 - a reload during the clear wait aborts instead of wiping the new layout
  ---
  duration_ms: 1.1165
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:202:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:203:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 120 - the clear button is disabled while read-only or running
  ---
  duration_ms: 1.1913
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\canvas-clear.test.mjs:211:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/canvas-clear.test.mjs:214:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 125 - configuration update refetches every matching instance, updates ports and saves topics
  ---
  duration_ms: 6.2915
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:106:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## pr424 — 126 - older in-flight info cannot overwrite a post-config refresh
  ---
  duration_ms: 2.9088
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:125:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 127 - failed info refresh preserves previously verified topics and names
  ---
  duration_ms: 2.5814
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:138:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:141:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 128 - state-only info preserves output bindings without marking static topics as verified
  ---
  duration_ms: 3.7408
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:147:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:150:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 129 - metadata poll cannot undo config-dependent info topics or downstream bindings
  ---
  duration_ms: 3.329
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:164:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 130 - explicit empty outputs clear bindings and stay empty through metadata polling
  ---
  duration_ms: 4.1788
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:178:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 131 - unverified static declarations still follow the metadata poll
  ---
  duration_ms: 2.8381
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:186:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 132 - state-only info allows a successful retry for the same input without force
  ---
  duration_ms: 2.8377
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:197:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:200:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 133 - actual renderer removes ports for an explicit empty output and updates format-only geometry
  ---
  duration_ms: 3.7243
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:220:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:221:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 134 - explicit empty outputs survive save/reload with state-only info
  ---
  duration_ms: 3.6507
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 135 - explicit empty outputs survive save/reload with offline driver
  ---
  duration_ms: 2.9419
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 136 - format-only outputs remain authoritative when metadata forces a card rebuild
  ---
  duration_ms: 3.6745
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:255:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:256:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 137 - legacy empty layouts without provenance still initialize from static declarations
  ---
  duration_ms: 3.2215
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:264:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:266:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 138 - restored processors revalidate saved output provenance once per page
  ---
  duration_ms: 3.277
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\config-topic-refresh.test.mjs:274:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/config-topic-refresh.test.mjs:278:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 240 - same-tool rows derive distinct names from output topics without device configuration
  ---
  duration_ms: 2.1506
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:93:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:100:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 241 - topic-based naming works for other tools and skips shared outputs
  ---
  duration_ms: 1.7586
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:104:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 242 - missing or indistinguishable output names fall back to card IDs
  ---
  duration_ms: 1.3123
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:111:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 243 - topic-derived names cannot collide with another instance ID
  ---
  duration_ms: 1.2287
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:119:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:120:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 244 - topic names are text rather than HTML
  ---
  duration_ms: 1.0825
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:126:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:127:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 245 - single-instance cards keep the existing tool name
  ---
  duration_ms: 1.1757
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:133:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:134:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 250 - an open modal follows live topic swaps without resetting instance status
  ---
  duration_ms: 1.4704
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:179:17)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr424 — 251 - multi-output instance prefixes are generic and do not require camera channel names
  ---
  duration_ms: 1.1442
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:191:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:192:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr424 — 252 - a shared multi-output prefix is insufficient to distinguish instances
  ---
  duration_ms: 1.0731
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr424\\agent-core\\web\\js\\startup-progress.test.mjs:198:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr424/agent-core/web/js/startup-progress.test.mjs:199:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 112 - cancel leaves the shared layout untouched and does not claim the edit lock
  ---
  duration_ms: 3.661
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:58:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:59:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## pr392 — 113 - clear saves one empty layout, removes all cards and stops browser sources
  ---
  duration_ms: 1.3699
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:67:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:68:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 114 - unknown or running project state refuses to clear before confirmation
  ---
  duration_ms: 1.5772
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:85:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:87:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 115 - another editor prevents deletion
  ---
  duration_ms: 1.4051
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:96:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:97:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 116 - a failed layout write keeps the cards visible and reports an uncertain result
  ---
  duration_ms: 1.4161
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:111:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 117 - clear waits for a previous autosave before writing the empty layout
  ---
  duration_ms: 1.4074
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:122:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 118 - a project that starts during clear preparation prevents the layout write
  ---
  duration_ms: 1.8154
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:142:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:143:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 119 - a write that times out but did land is reported as cleared and stops browser sources
  ---
  duration_ms: 3.4712
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:151:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:152:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 120 - a 403 reloads once and says the edit lock was lost, not the network
  ---
  duration_ms: 1.8157
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:166:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 121 - a pending autosave is flushed, not dropped, when the clear is then aborted
  ---
  duration_ms: 1.6997
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:178:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:179:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 122 - saves attempted during the clear are replayed once it ends
  ---
  duration_ms: 1.4942
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:188:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 123 - a reload during the clear wait aborts instead of wiping the new layout
  ---
  duration_ms: 1.5724
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:202:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:203:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 124 - the clear button is disabled while read-only or running
  ---
  duration_ms: 1.2566
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\canvas-clear.test.mjs:211:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/canvas-clear.test.mjs:214:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 129 - configuration update refetches every matching instance, updates ports and saves topics
  ---
  duration_ms: 6.5281
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:106:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## pr392 — 130 - older in-flight info cannot overwrite a post-config refresh
  ---
  duration_ms: 2.7026
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:125:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 131 - failed info refresh preserves previously verified topics and names
  ---
  duration_ms: 2.5801
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:138:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:141:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 132 - state-only info preserves output bindings without marking static topics as verified
  ---
  duration_ms: 2.5555
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:147:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:150:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 133 - metadata poll cannot undo config-dependent info topics or downstream bindings
  ---
  duration_ms: 5.0955
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:164:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 134 - explicit empty outputs clear bindings and stay empty through metadata polling
  ---
  duration_ms: 2.7298
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:178:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 135 - unverified static declarations still follow the metadata poll
  ---
  duration_ms: 2.7066
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:186:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 136 - state-only info allows a successful retry for the same input without force
  ---
  duration_ms: 3.976
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:197:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:200:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 137 - actual renderer removes ports for an explicit empty output and updates format-only geometry
  ---
  duration_ms: 4.0897
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:220:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:221:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 138 - explicit empty outputs survive save/reload with state-only info
  ---
  duration_ms: 2.8556
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 139 - explicit empty outputs survive save/reload with offline driver
  ---
  duration_ms: 2.8665
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 140 - format-only outputs remain authoritative when metadata forces a card rebuild
  ---
  duration_ms: 3.195
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:255:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:256:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 141 - legacy empty layouts without provenance still initialize from static declarations
  ---
  duration_ms: 3.4175
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:264:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:266:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 142 - restored processors revalidate saved output provenance once per page
  ---
  duration_ms: 4.3244
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\config-topic-refresh.test.mjs:274:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/config-topic-refresh.test.mjs:278:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 247 - same-tool rows derive distinct names from output topics without device configuration
  ---
  duration_ms: 2.1288
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:93:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:100:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 248 - topic-based naming works for other tools and skips shared outputs
  ---
  duration_ms: 1.1733
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:104:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 249 - missing or indistinguishable output names fall back to card IDs
  ---
  duration_ms: 1.0959
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:111:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 250 - topic-derived names cannot collide with another instance ID
  ---
  duration_ms: 1.3203
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:119:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:120:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 251 - topic names are text rather than HTML
  ---
  duration_ms: 1.2405
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:126:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:127:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 252 - single-instance cards keep the existing tool name
  ---
  duration_ms: 1.3041
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:133:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:134:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 257 - an open modal follows live topic swaps without resetting instance status
  ---
  duration_ms: 1.7688
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:179:17)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## pr392 — 258 - multi-output instance prefixes are generic and do not require camera channel names
  ---
  duration_ms: 1.3524
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:191:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:192:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## pr392 — 259 - a shared multi-output prefix is insufficient to distinguish instances
  ---
  duration_ms: 1.1193
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\pr392\\agent-core\\web\\js\\startup-progress.test.mjs:198:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/pr392/agent-core/web/js/startup-progress.test.mjs:199:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 112 - cancel leaves the shared layout untouched and does not claim the edit lock
  ---
  duration_ms: 5.2665
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:58:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:59:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## integration — 113 - clear saves one empty layout, removes all cards and stops browser sources
  ---
  duration_ms: 1.0551
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:67:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:68:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 114 - unknown or running project state refuses to clear before confirmation
  ---
  duration_ms: 1.0847
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:85:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:87:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 115 - another editor prevents deletion
  ---
  duration_ms: 0.7328
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:96:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:97:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 116 - a failed layout write keeps the cards visible and reports an uncertain result
  ---
  duration_ms: 0.7633
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:111:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 117 - clear waits for a previous autosave before writing the empty layout
  ---
  duration_ms: 0.832
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:122:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 118 - a project that starts during clear preparation prevents the layout write
  ---
  duration_ms: 0.767
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:142:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:143:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 119 - a write that times out but did land is reported as cleared and stops browser sources
  ---
  duration_ms: 1.9986
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:151:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:152:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 120 - a 403 reloads once and says the edit lock was lost, not the network
  ---
  duration_ms: 0.8776
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:166:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 121 - a pending autosave is flushed, not dropped, when the clear is then aborted
  ---
  duration_ms: 0.7655
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:178:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:179:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 122 - saves attempted during the clear are replayed once it ends
  ---
  duration_ms: 0.6593
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:188:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 123 - a reload during the clear wait aborts instead of wiping the new layout
  ---
  duration_ms: 1.1068
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:202:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:203:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 124 - the clear button is disabled while read-only or running
  ---
  duration_ms: 1.002
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\canvas-clear.test.mjs:211:1'
  failureType: 'testCodeFailure'
  error: '_clearCanvas is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:12:4
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    fixture (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:53:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/canvas-clear.test.mjs:214:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 129 - configuration update refetches every matching instance, updates ports and saves topics
  ---
  duration_ms: 3.4464
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:106:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.start (node:internal/test_runner/test:1262:17)
    startSubtestAfterBootstrap (node:internal/test_runner/harness:387:17)
  ...

## integration — 130 - older in-flight info cannot overwrite a post-config refresh
  ---
  duration_ms: 2.1215
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:121:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:125:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 131 - failed info refresh preserves previously verified topics and names
  ---
  duration_ms: 1.9669
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:138:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:141:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 132 - state-only info preserves output bindings without marking static topics as verified
  ---
  duration_ms: 2.0405
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:147:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:150:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 133 - metadata poll cannot undo config-dependent info topics or downstream bindings
  ---
  duration_ms: 3.3201
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:164:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:167:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 134 - explicit empty outputs clear bindings and stay empty through metadata polling
  ---
  duration_ms: 1.4921
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:178:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 135 - unverified static declarations still follow the metadata poll
  ---
  duration_ms: 1.7257
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:186:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:189:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 136 - state-only info allows a successful retry for the same input without force
  ---
  duration_ms: 1.383
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:197:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:200:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 137 - actual renderer removes ports for an explicit empty output and updates format-only geometry
  ---
  duration_ms: 1.6854
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:220:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:221:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 138 - explicit empty outputs survive save/reload with state-only info
  ---
  duration_ms: 1.4598
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 139 - explicit empty outputs survive save/reload with offline driver
  ---
  duration_ms: 1.5162
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:239:3'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:240:15)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 140 - format-only outputs remain authoritative when metadata forces a card rebuild
  ---
  duration_ms: 2.5239
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:255:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    domHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:213:13)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:256:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 141 - legacy empty layouts without provenance still initialize from static declarations
  ---
  duration_ms: 2.3465
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:264:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:266:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 142 - restored processors revalidate saved output provenance once per page
  ---
  duration_ms: 2.1203
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\config-topic-refresh.test.mjs:274:1'
  failureType: 'testCodeFailure'
  error: '_refreshConfiguredTopics is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:13
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    refreshHarness (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:83:15)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/config-topic-refresh.test.mjs:278:13)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 250 - same-tool rows derive distinct names from output topics without device configuration
  ---
  duration_ms: 1.4541
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:93:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:100:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 251 - topic-based naming works for other tools and skips shared outputs
  ---
  duration_ms: 0.877
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:103:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:104:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 252 - missing or indistinguishable output names fall back to card IDs
  ---
  duration_ms: 1.0603
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:110:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:111:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 253 - topic-derived names cannot collide with another instance ID
  ---
  duration_ms: 1.3813
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:119:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:120:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 254 - topic names are text rather than HTML
  ---
  duration_ms: 1.141
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:126:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:127:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 255 - single-instance cards keep the existing tool name
  ---
  duration_ms: 0.8263
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:133:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:134:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 260 - an open modal follows live topic swaps without resetting instance status
  ---
  duration_ms: 1.253
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:176:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:179:17)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
    Test.postRun (node:internal/test_runner/test:1542:19)
  ...

## integration — 261 - multi-output instance prefixes are generic and do not require camera channel names
  ---
  duration_ms: 1.2361
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:191:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:192:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...

## integration — 262 - a shared multi-output prefix is insufficient to distinguish instances
  ---
  duration_ms: 0.9327
  type: 'test'
  location: 'D:\\phanthymotus-driver\\.worktrees\\core-integration-424-392\\validation\\audit\\snapshots\\integration\\agent-core\\web\\js\\startup-progress.test.mjs:198:1'
  failureType: 'testCodeFailure'
  error: '_showStartupModal is not defined'
  code: 'ERR_TEST_FAILURE'
  name: 'ReferenceError'
  stack: |-
    evalmachine.<anonymous>:2:1
    Script.runInContext (node:vm:149:12)
    Script.runInNewContext (node:vm:154:17)
    runInNewContext (node:vm:310:38)
    startupModal (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:82:16)
    modalNames (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:91:42)
    TestContext.<anonymous> (file:///D:/phanthymotus-driver/.worktrees/core-integration-424-392/validation/audit/snapshots/integration/agent-core/web/js/startup-progress.test.mjs:199:20)
    Test.runInAsyncScope (node:async_hooks:227:14)
    Test.run (node:internal/test_runner/test:1402:25)
    Test.processPendingSubtests (node:internal/test_runner/test:974:18)
  ...