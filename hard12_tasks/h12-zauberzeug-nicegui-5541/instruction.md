You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

query_parameters not returned with wildcard routing

### First Check

- [x] I added a very descriptive title here.
- [x] This is not a Q&A. I am sure something is wrong with NiceGUI or its documentation.
- [x] I used the GitHub search to find a similar [issue](https://github.com/zauberzeug/nicegui/issues) and came up empty.

### Example Code

```python
from nicegui import ui
from nicegui.page_arguments import PageArguments


def main():
    ui.link('Go to item with query', '/item?color=red')
    ui.label('Main page')


def item_handler(args: PageArguments):
    ui.label(str(args))
    ui.link('Back', '/')


ui.sub_pages({
    '/': main,
    '/item': item_handler
}, show_404=False)

ui.run()
```

### Description

The wildcard routing introduced on #5440 doesn't populate `PageArguments` `query_parameters`

### NiceGUI Version

3.2.0 with #5440 cherry-picked on top while I wait for 3.4

### Python Version

Python 3.12.2

### Browser

Other

### Operating System

Linux

### Additional Context

Already fixed on my branch, PR incoming...
