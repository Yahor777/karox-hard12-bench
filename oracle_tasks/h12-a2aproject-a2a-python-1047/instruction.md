You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

THE TASK GIVEN TO THE OTHER DEVELOPER:

You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

DefaultRequestHandlerV2._setup_active_task registers empty push subscriptions due to proto3 truthiness check

## Bug

`DefaultRequestHandlerV2._setup_active_task` registers a push-notification subscription on **every** `SendMessage` request that carries a `SendMessageConfiguration`, even when the caller did not set `task_push_notification_config`. Result: empty-URL rows accumulate in the `push_notification_configs` table and (depending on the configured `PushNotificationSender`) can throw at send time with `httpx.UnsupportedProtocol`.

## Root cause

`a2a/server/request_handlers/default_request_handler_v2.py` (1.0.2) lines 215–219:

```python
if (
    self._push_config_store
    and params.configuration
    and params.configuration.task_push_notification_config
):
    await self._push_config_store.set_info(
        task_id,
        params.configuration.task_push_notification_config,
        call_context,
    )
```

Both `params.configuration` and `params.configuration.task_push_notification_config` are **proto3 message fields**, and in proto3 Python every message — including a default-constructed empty one — has `bool() == True`. The condition therefore fires on every `SendMessage` whose request carries any `SendMessageConfiguration`, regardless of whether the caller actually requested push notifications.

Reproducer:

```python
from a2a.types.a2a_pb2 import SendMessageConfiguration, TaskPushNotificationConfig

cfg = SendMessageConfiguration()
print(bool(cfg))                                            # True
print(bool(cfg.task_push_notification_config))              # True
print(cfg.HasField("task_push_notification_config"))        # False
print(bool(TaskPushNotificationConfig()))                   # True (also unconditionally)
```

## Real-world trigger

Callers commonly send `SendMessageConfiguration(return_immediately=True)` to dispatch a long-running task and pick up the result later via `tasks/get` or push notifications they registered separately. With the current code, every such call registers an empty-URL subscription as a side effect, which then either:

- delivers nothing silently (if the sender no-ops on empty URL), or
- throws `httpx.UnsupportedProtocol: Request URL is missing an 'http://' or 'https://' protocol` on the first state transition (default `BasePushNotificationSender`).

We hit (b) in production: a consumer using `SendMessageConfiguration(return_immediately=True)` accumulated 3 empty-URL rows in the SQLite store before we noticed.

## Suggested fix

Replace the truthiness checks with `HasField`, the documented proto3 way to test optional message-typed presence:

```python
if (
    self._push_config_store
    and params.HasField('configuration')
    and params.configuration.HasField('task_push_notification_config')
):
    await self._push_config_store.set_info(...)
```

`HasField` works for message-typed fields and `optional`-marked scalars, and the same pattern is already used elsewhere in this file (line 141: `if params.HasField('page_size'):`).

A defensive store implementation should additionally reject (or skip) empty-`url` configs at `set_info`, but the root cause sits in the handler.

## Environment

- `a2a-sdk==1.0.2`
- Python 3.12
- `DefaultRequestHandlerV2`, `DatabasePushNotificationConfigStore`

## Workaround we shipped

Our downstream consumer skips and warns on empty `url` in its `set_info` override, and a boot-time sweeper GCs the table on agent restart. Happy to remove both layers once this is fixed upstream.
