You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

app.on_exception cannot display ui.notification for errors thrown by background tasks called via ui.timer anymore

### First Check

- [x] I added a very descriptive title here.
- [x] This is not a Q&A. I am sure something is wrong with NiceGUI or its documentation.
- [x] I used the GitHub search to find a similar [issue](https://github.com/zauberzeug/nicegui/issues) and came up empty.

### Example Code

```python
from nicegui import app, ui


@ui.page("/")
async def index():
    ui.label("Executing failing background task (using ui.timer)")
    ui.timer(interval=0, callback=lambda: print(1 / 0), once=True)


def handle_error(e: Exception):
    ui.notification(f"An error occurred: {str(e)}", position="top")


app.on_exception(handle_error)

ui.run()
```

### Description

Hi nicegui team,

while upgrading nicegui in one of our projects we noticed a change of behaviour and are not sure if this is intended or a bug. Or maybe we are using nicegui the "wrong way" here?

What we have noticed:
Global exception handlers (i.e. app.on_exception) cannot display ui.notification for errors thrown by background tasks which have been triggered by ui.timer anymore.

Until 2.22.2 the notification was displayed.
Starting with 2.23.0 (and also with 3.0.2) the notification is not displayed anymore and a RuntimeError is logged (see below)

```
RuntimeError: The current slot cannot be determined because the slot stack for this task is empty.
This may happen if you try to create UI from a background task.
To fix this, enter the target slot explicitly using `with container_element:`.
```

I believe this was the change that caused the change of behaviour: https://github.com/zauberzeug/nicegui/pull/5011/files#diff-c5e9731d7e9ddd2692517c65e97eb9808ba0a8d4e5e7d877e69d9ab90d91dca5


### NiceGUI Version

2.24.2

### Python Version

3.12.7

### Browser

Edge

### Operating System

Windows

### Additional Context

_No response_
