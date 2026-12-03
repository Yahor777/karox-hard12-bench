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

[sdk] `dsl.set_container_image` doesn't work within `dsl.ParallelFor`

### Environment

*  KFP version: 2.14.6
*  KFP SDK version: 2.14.6
*  All dependencies version:
kfp                       2.14.6
kfp-pipeline-spec         2.14.6 
kfp-server-api            2.14.6


### Steps to reproduce


1. compile and run this pipeline:

```python
from kfp import dsl
from kfp import compiler


# A tiny container-based component whose image is provided at runtime.
@dsl.component
def show_python_info(message: str):
    import sys

    print(f"{message = }, {sys.version = }")


@dsl.pipeline(
    name="dynamic-image-pipeline",
    description="Test pipeline to run a step with a dynamically provided image",
)
def dynamic_image_pipeline(
    step_image: str = "python:3.11-slim",  # change at run time
    message: str = "hello from a dynamic image!",
):
    with dsl.ParallelFor(items=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]) as i:
        op = show_python_info(message=f"iou {i}")
        op.set_container_image(step_image)
        op.set_caching_options(False)


if __name__ == "__main__":
    compiler.Compiler().compile(
        pipeline_func=dynamic_image_pipeline,
        package_path="test-image.yaml",
    )
```

2. Then it crashes with no clear error except from the console:

<img width="804" height="165" alt="Image" src="https://github.com/user-attachments/assets/3ecba017-e4c0-4fbd-b7ff-753af2ce5b06" />

<img width="1911" height="885" alt="Image" src="https://github.com/user-attachments/assets/8295c5c7-a561-4054-ae1f-3cf487a80585" />

### Expected result

All jobs should run with the supplied dynamic docker image


### Materials and Reference

<!-- Help us debug this issue by providing resources such as: sample code, background context, or links to references. -->

---

<!-- Don't delete message below to encourage users to support your issue! -->
Impacted by this bug? Give it a 👍. 
