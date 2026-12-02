You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Duplicate negative shown in help for a “bool | None” parameter

The following minimal example:

```
import cyclopts
from typing import Annotated

app = cyclopts.App()

@app.default
def cmd(
    *,
    param: Annotated[bool | None, cyclopts.Parameter(negative=“—negative”)] = None,
):
    pass
```

Shows a duplicate `—negative` in the help text when you simply pass `—help` to the command.

From what I can tell, it’s an issue with the union with None, as the same example with a simple bool type does not exhibit this issue.
