You are the ACCEPTANCE ORACLE for a software change that another developer is implementing right now in a separate copy of this repository. You will never see their change. Your job is to write executable acceptance tests, against the repository as it is now, that a correct implementation of the task below must pass. Do NOT implement the change. Do not modify any existing file. Create only the new files named below.

Work in this order.

1. Read the task fully. List every concrete behavior it states or implies: inputs, outputs, names, signatures, return types and shapes, error types and messages, defaults, and what must keep working.

2. Trace the affected behavior through the code before writing any test:
   - the entry point a user of this repository would call for the task's scenario;
   - the producers and consumers of the data the task changes;
   - sibling implementations of the same concept (another backend, dialect, format, subclass, or mode). Note how each handles the analogous case;
   - lifecycle or state transitions the behavior passes through (registration and removal, queued then executed, attached then detached, created then reset);
   - the configurations or modes the project's own CI or test configuration runs.
   Write this trace as a comment block at the top of the test file, with file:line references.

3. Write a SMALL acceptance suite of 3 to 8 tests in ONE new file. Name it test_karox_oracle.py and put it in the directory where the repository's existing tests for this code live, so that their conftest and fixtures apply. Cover:
   - each concrete example in the task, with its distinguishing inputs kept verbatim (do not minimize away a detail of the example);
   - one generalization of the example that the trace shows the same code must handle (a second code path, a sibling, or a state transition);
   - one input that must be rejected or left unchanged, if the task implies one;
   - one existing behavior the change must preserve.
   Every expected value must come from the task text, from an existing test or fixture, from documentation, or from how a sibling implementation behaves. Put that source in a comment on the assertion (`# source: task "..."` or `# source: path:line`). If the task leaves an expected value genuinely open, do not assert it: test only what is determined.
   Exercise behavior through public entry points, not private helpers, unless the task names the helper.

4. Create .karox_oracle/run.sh: a bash script that runs ONLY your test file from the repository root with the repository's own test runner and environment, and passes `-rA -p no:cacheprovider` to pytest (or the runner's equivalent full per-test report).

5. Run run.sh once on the current repository. Tests for the new behavior are expected to FAIL now, by an assertion, or by an ImportError or AttributeError for an API the task asks to add. Tests for preserved behavior must PASS now. If a test fails for any other reason (your own mistake in setup, a wrong fixture, a syntax error), fix the test, not the repository. Do not weaken an assertion just to make it pass now.

Finish by replying with one line per test: the test name, which behavior it checks, and whether it currently passes or fails.

THE TASK GIVEN TO THE OTHER DEVELOPER:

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


