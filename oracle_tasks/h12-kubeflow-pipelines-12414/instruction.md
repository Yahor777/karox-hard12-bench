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
