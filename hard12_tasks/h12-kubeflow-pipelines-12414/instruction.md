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
