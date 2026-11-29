You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[sdk] [bug] [set_accelerator_limit] rejects valid accelerator counts (only allows 0, 1, 2, 4, 8, 16)

### Environment

- **KFP version:** 2.15.2
- **KFP SDK version:** 2.15.2
- **All dependencies version (`pip list | grep kfp`):**

```
kfp                  2.15.2
kfp-pipeline-spec    0.6.0
```

### Steps to reproduce

```python
from kfp import dsl

@dsl.component
def my_component():
    pass

@dsl.pipeline
def my_pipeline():
    # Any value not in {0, 1, 2, 4, 8, 16} raises ValueError
    my_component().set_accelerator_limit(3)   # ValueError
    my_component().set_accelerator_limit(32)  # ValueError
    my_component().set_accelerator_limit(128) # ValueError
```

Running the above raises:

```
ValueError: 'limit' must be one of 0, 1, 2, 4, 8, 16.
```

The validation is implemented in `sdk/python/kfp/dsl/pipeline_task.py` using a hardcoded allowlist regex:

```python
if isinstance(limit, str) and re.match(r'^0$|^1$|^2$|^4$|^8$|^16$', limit) is None:
    raise ValueError(f'{"limit"!r} must be one of 0, 1, 2, 4, 8, 16.')
```

### Expected result

Any non-negative integer should be accepted. Kubernetes imposes no restriction on accelerator resource counts — values like `3`, `5`, `32`, or `128` are valid and commonly needed in multi-GPU training workloads.

The method should behave consistently with `set_cpu_request` and `set_memory_limit`, which use pattern-based validation rather than an arbitrary allowlist.

There is also a minor bug in the error message: the f-string `f'{"limit"!r} must be one of 0, 1, 2, 4, 8, 16.'` produces the literal text `'limit' must be one of 0, 1, 2, 4, 8, 16.` rather than including the actual value passed.

### Materials and Reference

- Relevant source: [`sdk/python/kfp/dsl/pipeline_task.py`, `set_accelerator_limit`](https://github.com/kubeflow/pipelines/blob/master/sdk/python/kfp/dsl/pipeline_task.py)
- Kubernetes docs confirm no restriction on resource count values: https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/

---

Impacted by this bug? Give it a 👍.

