You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Bug: CLI preserve import errors

**Describe the bug**
When `faststream run` imports an app module and that module fails with a nested `ModuleNotFoundError`, the CLI can hide the original exception and report the app path as invalid instead.

In other words, FastStream treats an import error inside the target module as if the target module itself could not be found.

**How to reproduce**
Include source code:

```python
from faststream import FastStream
from faststream.rabbit import RabbitBroker
import missing_module

broker = RabbitBroker()
app = FastStream(broker)
```

And/Or steps to reproduce the behavior:

1. Save the code above as `playground.py`
2. Run the command from a different working directory than the file location, for example with `--app-dir`:
   ```bash
   uv run faststream run --app-dir .. playground:app
   ```
3. Observe the CLI output

**Expected behavior**
FastStream should preserve the original import error and show something like:

```text
ModuleNotFoundError: No module named 'missing_module'
```

**Observed behavior**
The original exception is hidden, and the CLI reports a misleading app import/path error instead, for example:

```text
[Errno 2] No such file or directory: '/path/to/current/working/directory/playground.py'
Usage: faststream run [OPTIONS] APP
Try 'faststream run --help' for help.

Error: Invalid value: Please, input module like [python_file:docs_object] or [module:attribute]
```

**Screenshots**
Not applicable.

**Environment**
Output of `faststream -v`:

```text
Running FastStream 0.6.7 with CPython 3.10.19 on Darwin
```

**Additional context**
This seems to happen because the CLI catches any `ModuleNotFoundError` raised during `importlib.import_module(...)` and assumes the requested app module is missing.

That works for cases where the app module itself cannot be imported, but it also catches nested import errors from inside the app module, such as a missing dependency. In that case the original `ModuleNotFoundError` should be re-raised instead of being converted into an invalid app path error.


