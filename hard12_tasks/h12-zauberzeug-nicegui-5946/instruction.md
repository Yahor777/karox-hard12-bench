You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ui.on_exception is not catching from async handlers

### First Check

- [x] I added a very descriptive title here.
- [x] This is not a security issue (those should be reported via the [security advisory](https://github.com/zauberzeug/nicegui/security/advisories/new) instead).
- [x] This is not a Q&A. I am sure something is wrong with NiceGUI or its documentation.
- [x] I used the GitHub search to find a similar [issue](https://github.com/zauberzeug/nicegui/issues) and came up empty.

### Example Code

```python
from nicegui import ui


async def raise_async():
    raise RuntimeError("Error from async")


def raise_sync():
    raise RuntimeError("Error from sync")


ui.button("raise error in from async", on_click=raise_async)
ui.button("raise error in from sync", on_click=raise_sync)

ui.on_exception(lambda e: ui.notify(f"An error occurred: {e}", type="negative", timeout=0, close_button=True))
ui.run()
```

### Description

With _nicegui_ version 3.9.0 the above code works as expected and I see the `ui.notification` for both functions (also for the `async` function).

This is not working with _nicegui_ version 3.10.0. I see the traceback, but the `ui.notification` is not showing.

### NiceGUI Version

3.10.0

### Python Version

3.14.1

### Browser

Chrome

### Operating System

Linux

### Additional Context

_No response_
