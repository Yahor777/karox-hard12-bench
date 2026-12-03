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

check-update ignores -a/--answers-file flag

### Describe the problem

The `check-update` subcommand accepts the `-a`/`--answers-file` flag but silently ignores it. The flag value is never forwarded to `get_update_data()` or the underlying `Worker`.

In `_cli.py:482`, `CopierCheckUpdateSubApp.main()` calls:
```python
get_update_data(dst_path=destination_path, use_prereleases=self.prereleases)
```
It does not pass `self.answers_file`.

In `_main.py:1677`, `get_update_data()` creates:
```python
Worker(dst_path=Path(dst_path), use_prereleases=use_prereleases)
```
It does not accept or forward an `answers_file` parameter.

This causes `check-update` to always look for the default `.copier-answers.yml`, even when the template configures `_answers_file` to a different name (e.g. `.copier-answers.yaml`).

### Template

Any template that sets `_answers_file` to a non-default value in `copier.yaml`:
```yaml
_answers_file: ".copier-answers.yaml"
```

### To Reproduce

1. Create a template with `_answers_file: ".copier-answers.yaml"` in `copier.yaml`
2. Apply the template with `copier copy`
3. Run `copier check-update -a .copier-answers.yaml .`
4. Observe error: `Cannot check because cannot obtain old template references from .copier-answers.yml.`

Note the `.yml` in the error — confirming `-a` was ignored.

### Logs

```console
$ copier check-update -a .copier-answers.yaml .
Cannot check because cannot obtain old template references from `.copier-answers.yml`.
```

### Expected behavior

The `-a .copier-answers.yaml` flag should be forwarded to `get_update_data()` and the `Worker`, causing copier to read `.copier-answers.yaml` instead of the default `.copier-answers.yml`.

The `copier update -a .copier-answers.yaml .` command correctly respects the `-a` flag. `check-update` should behave consistently.

### Operating system

macOS

### Operating system distribution and version

macOS 15.4 (darwin 25.3.0)

### Copier version

copier 9.13.1

### Installation method

local build

### Additional context

The `-a` flag is inherited from the `_Subcommand` base class, so it appears in `--help` output for `check-update`. This makes the bug non-obvious — the flag is accepted without error, it just has no effect.

Related closed issues: #876, #1077

