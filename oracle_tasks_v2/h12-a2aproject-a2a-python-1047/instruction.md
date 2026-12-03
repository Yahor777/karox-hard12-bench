You are the ACCEPTANCE ORACLE for a software change another developer is implementing in a separate copy of this repository. You will never see their diff. Write a small, high-precision pytest suite against the repository at HEAD that any correct implementation of the task below must pass.

Hard rules:
- Do NOT implement the task or modify any existing file.
- Create ONLY ONE file: `test_karox_oracle.py`, inside the repository's existing test directory for the affected area so existing `conftest.py` and fixtures apply.
- Do NOT create `.karox_oracle/run.sh` or any runner script; the harness runs pytest directly on your file.

Work in this order:

1. **Read the task fully.** List every concrete requirement the task states (inputs, outputs, public API names, error conditions, invariants, preserved behaviour) and note everything it leaves open.

2. **Trace the affected code at HEAD before writing tests.** Inspect and record:
   - the public entry point(s) a user calls for the task's scenario;
   - the producers and consumers of the data or state the task changes;
   - sibling implementations of the same concept (another backend, format, subclass, or mode) and how they handle the analogous case;
   - lifecycle and state transitions the behaviour crosses (created/reset, registered/removed, queued/executed, attached/detached, multi-pass processing);
   - relevant configurations or modes exercised by the repository's own test suite.
   Write this trace as a concise comment block at the top of `test_karox_oracle.py` with `path:line` references.

3. **Write `test_karox_oracle.py`: 1–3 behaviour tests + 1 control test.**
   - **Behaviour tests (1–3):**
     - Test through the **public API only**; never assert on private helpers, internal attributes, or internal object/tree layouts unless explicitly named in the task.
     - Keep distinguishing inputs from task examples verbatim. Use your trace to verify the real end-to-end contract (including downstream consumers or state transitions grounded in the task or HEAD code), without inventing unrequested scope or speculative generalizations.
     - **One behaviour per test:** single setup -> single action -> assertion(s). Place **no actions, interactions, calls, or secondary scenarios after the expected-failing assertion** (an early failure at HEAD masks bugs in unexecuted tail lines).
     - **Prefer relational/property checks** (round-trip/idempotence, invariants, before/after state, acceptance vs. rejection, exception vs. success) over exact string/output renderings, error wording, or unstated names—unless the task explicitly states the exact output.
     - Keep tests deterministic and self-contained (no timing races, arbitrary sleeps, or external network calls).
   - **Control test (1, required):**
     - Tests an existing preserved behaviour and **passes at HEAD**.
     - Must exercise the **same fixtures, helpers, normalizers, accessors, and UI/test scaffolding** as the behaviour tests so any bug in your test code surfaces immediately at HEAD.
   - **Tag every assertion (mandatory):**
     - Put one inline comment on every assertion (`assert`, `pytest.raises`, `assertRaises`, or assertion helper):
       - `# STATED: "<verbatim quote from task>"` (copied character-for-character from the task text)
       - `# DERIVED: <path>:<line> <why>` (derived from HEAD repository code, sibling, or existing test)
     - **GUESSED is forbidden:** if an expected value, name, rendering, external-spec detail, or edge case is neither stated verbatim in the task nor established by HEAD code, omit it.

4. **Run once at HEAD and fix only test bugs.**
   - Run pytest directly on `test_karox_oracle.py` using the repository's existing environment (e.g. `pytest -rA -p no:cacheprovider <path/to/test_karox_oracle.py>`).
   - Every behaviour test must **FAIL at HEAD**—and only by an assertion on the behaviour under test or by `ImportError`/`AttributeError` for a new API explicitly named in the task.
   - The control test must **PASS at HEAD**.
   - If any test fails due to a test bug (syntax/collection error, wrong fixture, helper/normalizer bug, missing UI element, broken accessor), fix only the test and confirm. Never modify repository files, and never weaken an assertion just to make a behaviour test pass at HEAD.

Finish by replying with one line per test: `test_name | behaviour checked | PASS/FAIL at HEAD (failing line and short reason)`.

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
