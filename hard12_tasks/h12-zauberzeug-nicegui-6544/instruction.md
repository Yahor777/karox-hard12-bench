You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

One element that fails to serialize blocks every later update to the page

### First Check

- [x] I added a very descriptive title here.
- [x] This is not a security issue (those should be reported via the [security advisory](https://github.com/zauberzeug/nicegui/security/advisories/new) instead).
- [x] This is not a Q&A. I am sure something is wrong with NiceGUI or its documentation.
- [x] I used the GitHub search to find a similar [issue](https://github.com/zauberzeug/nicegui/issues) and came up empty.

### Example Code

```python
from nicegui import ui

table = ui.table(columns=[{'name': 'a', 'label': 'A', 'field': 'a'}], rows=[{'a': 1}])
label = ui.label('before')


def break_it():
    table.rows = ['not a dict']  # a mistake; with [{'a': 2}] everything works
    label.text = 'after'


ui.button('break', on_click=break_it)
ui.button('later', on_click=lambda: label.set_text('much later'))

ui.run()
```

### Description

Click "break", then "later". The bad row is a user mistake, so an error in the log is expected. But the error doesn't stay with the table: the label keeps showing "before", even after the valid `label.set_text('much later')`. The server logs `AttributeError: 'str' object has no attribute 'get'` again each time something new is queued. Only replacing the bad rows unblocks the page.

![One element that fails to serialize blocks every later update to the page](https://raw.githubusercontent.com/evnchn/nicegui/assets-main-bugs-1130/issue-assets/outbox-wedge-v2.png)

In `Outbox.loop`, the dict comprehension over `self.updates` calls the table's `_to_dict()`, which raises. That happens before `self.updates.clear()` and before `self.messages` are emitted. Every later update or message triggers another attempt, which fails again. As long as the failing element stays pending, no updates or messages (including notifications and `run_javascript`) reach that client; they are sent once the element serializes again.

<details><summary>How it was checked</summary>

Checked on main 8104d5a with the `screen` fixture in Chrome: after "break" and "later", `should_contain('much later')` fails. With `table.rows = [{'a': 2}]` instead, the same test passes. Any element whose `_to_dict()` raises seems to have the same effect; the table is just the easiest public way to trigger it. Found while fuzzing outbox sequences.

</details>

### NiceGUI Version

main (8104d5a, 4.1.0.post2)

### Python Version

3.14

### Browser

Chrome

### Operating System

macOS

### Additional Context

_No response_

