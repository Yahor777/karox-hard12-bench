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

`briefcase open` doesn't support `-a` option

### Describe the bug

Briefcase supports having multiple app definitions in a project. Many command support the `-a` option to select a single app from the list of all apps. However, the `open` command does not - it only supports opening *all* apps in a project.

### Steps to reproduce

1. Generate an empty project configuration for an app with a formal name of `App 1`
2. Add the following to the bottom of the generated `pyproject.toml`:
```
[tool.briefcase.app.app2]
formal_name = "App2"
description = "My second application"
long_description = """More details about the app should go here.
"""
sources = [
    "src/app2",
]
```
3. Duplicate the app content. From the same directory as `pyproject.toml`, run:
```
cp -r src/app1 src/app2
```
(or the windows equivalent, duplicating src/app1 as src/app2
4. Run `briefcase create`. Both `build/app1` and `build/app2` are created.
5. Run `briefcase update`. Observe from the console that both app1 and app2 are updated.
6. Run `briefcase update -a app1`. Observe from the console that only app1 is updated
7. Run `briefcase open`. Observe that both projects are opened (2 folders are opened in the file manager)
8. Run `briefcase open -a app1`
9. See error:
```
usage: briefcase open macOS app [-h] [-C KEY=VALUE] [-v] [-V] [--no-input]
                                [--log]
briefcase open macOS app: error: unrecognized arguments: -a app1
```
(the `macOS app` part will be platform specific)

### Expected behavior

`briefcase open -a app1` should open *just* app1.

### Screenshots

_No response_

### Environment

- Operating System: All (tested on macOS)
- Python version: All (tested on 3.13)
- Software versions:
  - Briefcase: 0.3.26+


### Logs

```

```


### Additional context

To fix this: look at the parts of `src/briefcase/commands/update.py` handle the `-a/--app` option in `add_options()` and `__call__()`. 

Open does not currently have an `add_options()` method; it will need one to add the `-a` option.

For testing, check the `test_update_app_single` test in `tests/commands/update/test_call.py`; an analogous test will be required for `open`.

There is an existing test for `test_open_single` - this test verifies that you can pass a single app *object*; but there's no testing of passing in an `app_name` via command line arguments.
