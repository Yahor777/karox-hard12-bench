You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Document sharp edges when using `ProcessPoolExecutor` in `tesseract_api.py`

### Description

See title.

### Steps to reproduce

When building a tesseract with the following setup
```yaml
# tesseract_config.yaml
name: "reproducer"
version: "0.0.1"
```

```python
# tesseract_api.py

from concurrent.futures import ProcessPoolExecutor
from pydantic import BaseModel


class InputSchema(BaseModel):
    pass


class OutputSchema(BaseModel):
    pass


def preprocess_fn(data_id: int):
    return data_id


def apply(inputs: InputSchema):

    data_ids = list(range(10))

    pool = ProcessPoolExecutor()
    futures = []

    for idx in data_ids:
        x = pool.submit(preprocess_fn, idx)
        futures.append(x)
        print(idx, "submitted")

    for f in futures:
        res = f.result()
        print(res, "done")

    return OutputSchema()
```
Running via the command below never finishes
```bash
tesseract run reproducer apply '{"inputs":{}}' --output-path outputs
```

### Logs

```bash

```

### OS

Mac

### Tesseract version

1.0.0
