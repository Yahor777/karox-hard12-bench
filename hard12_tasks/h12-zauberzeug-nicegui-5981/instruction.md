You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`ReferenceError` in `_get_server_instance()` when iterating over `gc.get_objects()`

### First Check

- [x] I added a very descriptive title here.
- [x] This is not a security issue (those should be reported via the [security advisory](https://github.com/zauberzeug/nicegui/security/advisories/new) instead).
- [x] This is not a Q&A. I am sure something is wrong with NiceGUI or its documentation.
- [x] I used the GitHub search to find a similar [issue](https://github.com/zauberzeug/nicegui/issues) and came up empty.

### Example Code

```python
import gc
import weakref

# Inject dead proxy into gc.get_objects()
_original = gc.get_objects

class _Weak:
    pass

# simulate weakref object in gc
def _patched():
    obj = _Weak()
    proxy = weakref.proxy(obj)
    del obj
    return [proxy] + _original()

gc.get_objects = _patched

# Minimal NiceGUI app
from fastapi import FastAPI
from nicegui import ui

app = FastAPI()

@ui.page("/")
def index():
    ui.label("Hello")

ui.run_with(app)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
```

### Description

The `_get_server_instance()` function introduced in [commit 2fcd89f](https://github.com/zauberzeug/nicegui/commit/2fcd89f61e4b6300a980a5effe37a79fe6f77e9b) can raise a `ReferenceError` when iterating over `gc.get_objects()`.

This function uses `gc.get_objects()` to find the uvicorn.Server instance, but it doesn't handle the case where a weakref proxy in the GC-tracked objects becomes invalid during iteration. When `isinstance()` is called on a dead proxy, it raises `ReferenceError: weakly-referenced object no longer exists`.


### NiceGUI Version

3.10.0

### Python Version

from 3.12 to 3.14

### Browser

Other

### Operating System

Linux

### Additional Context

_No response_
