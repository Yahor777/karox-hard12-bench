You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[sdk] KFP LocalRunner rejects components with optional Input[Dataset] argument even when not provided

## Environment

* __KFP SDK version__: 2.16.0
* __KFP SDK installation method__ (choose one): pip (`pip install kfp`)

* __All dependencies version__:

```
kfp                       2.16.0
kfp-kubernetes            2.16.0
kfp-pipeline-spec         2.16.0
kfp-server-api            2.16.0
```

* __Python version__: 3.11+ (tested on 3.11 and 3.14)
* __OS__: macOS / Linux

## Steps to reproduce

Define a KFP lightweight component with an **optional** `Input[Dataset]` artifact parameter that defaults to `None`:

```python
from kfp import dsl

@dsl.component(packages_to_install=["pandas"])
def my_component(
    output_data: dsl.Output[dsl.Dataset],
    input_data: dsl.Input[dsl.Dataset] = None,  # Optional input artifact
    input_path: str = "",
) -> None:
    """Component that accepts either an artifact or a file path."""
    import pandas as pd

    if input_data:
        df = pd.read_json(input_data.path, lines=True)
    elif input_path:
        df = pd.read_json(input_path, lines=True)
    else:
        raise ValueError("Provide input_data or input_path")

    df.to_json(output_data.path, orient="records", lines=True)
```

Attempt to run this component locally using **either** `SubprocessRunner` or `DockerRunner`, passing only the `input_path` parameter (not the artifact):

```python
from kfp import local

local.init(runner=local.SubprocessRunner(use_venv=False))

# Call without the optional input artifact
my_component(input_path="/path/to/data.jsonl")
```

## Expected result

The component should execute successfully since `input_data` is optional (defaults to `None`) and `input_path` is provided as an alternative input source. The component logic handles both cases.

## Actual result

```
ValueError: Input artifacts are not yet supported for local execution.
```

The error is raised **unconditionally** in `kfp/local/executor_input_utils.py:construct_executor_input()` whenever the component spec declares any input artifact, regardless of whether the artifact is actually provided in the call arguments:

```python
# executor_input_utils.py (line ~15)
input_artifact_keys = list(component_spec.input_definitions.artifacts.keys())
if input_artifact_keys and block_input_artifact:
    raise ValueError('Input artifacts are not yet supported for local execution.')
```

Additionally, `block_input_artifact` is hardcoded to `True` in `task_dispatcher.py:run_single_task()`:

```python
# task_dispatcher.py (line ~38)
outputs, _ = run_single_task_implementation(
    ...
    block_input_artifact=True,  # Hardcoded, not configurable
    ...
)
```

This means:

1. The check examines the **component spec** (what the function signature declares), not the **call arguments** (what was actually passed).
2. Optional `Input[Dataset]` parameters with `= None` defaults are still registered in the component spec as input artifacts.
3. Both `SubprocessRunner` and `DockerRunner` are affected — the check runs before the runner type is even considered.
4. There is no way to override this behavior through any public API.

## Impact

This prevents local testing of components that use the common pattern of supporting multiple input sources (KFP artifact for pipeline chaining + PVC/file path as an alternative). Users are forced to either:

- Call `component.python_func()` directly, bypassing the KFP local execution framework entirely (loses subprocess isolation, pip install simulation, and artifact management)
- Remove the `Input[Dataset]` parameter from the component, losing the ability to chain with upstream components in pipelines
- Maintain two component definitions — one with the artifact param for cluster deployment, one without for local testing

## Proposed fix

The check in `construct_executor_input` should distinguish between:

1. **Input artifacts present in the spec AND provided in arguments** → attempt to resolve (may still fail if resolution isn't implemented)
2. **Input artifacts present in the spec but NOT provided in arguments** → skip, treat as `None`

A minimal fix:

```python
# executor_input_utils.py
input_artifact_keys = list(component_spec.input_definitions.artifacts.keys())
# Only block if input artifacts are both declared AND actually provided
provided_artifact_keys = [k for k in input_artifact_keys if k in arguments]
if provided_artifact_keys and block_input_artifact:
    raise ValueError('Input artifacts are not yet supported for local execution.')
```

This would allow components with optional `Input[Dataset]` parameters to run locally when the artifact is not provided, while still blocking when an actual artifact value is passed (until full artifact support is implemented).

