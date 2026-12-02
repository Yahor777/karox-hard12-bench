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

`briefcase open` doesn't support `-a` option

### Describe the bug

Briefcase supports having multiple app definitions in a project. Many command support the `-a` option to select a single app from the list of all apps. However, the `open` command does not - it only supports opening *all* apps in a project.

### Steps to reproduce

1. Generate an empty project configuration for an app with a formal name of `App 1`
2. Add the following to the bottom of the generated `pyproject.toml`:
```
[tool.briefcase.app.app2]
formal_name = "App2"
description = "My second application"
long_description = """More details about the app should go here.
"""
sources = [
    "src/app2",
]
```
3. Duplicate the app content. From the same directory as `pyproject.toml`, run:
```
cp -r src/app1 src/app2
```
(or the windows equivalent, duplicating src/app1 as src/app2
4. Run `briefcase create`. Both `build/app1` and `build/app2` are created.
5. Run `briefcase update`. Observe from the console that both app1 and app2 are updated.
6. Run `briefcase update -a app1`. Observe from the console that only app1 is updated
7. Run `briefcase open`. Observe that both projects are opened (2 folders are opened in the file manager)
8. Run `briefcase open -a app1`
9. See error:
```
usage: briefcase open macOS app [-h] [-C KEY=VALUE] [-v] [-V] [--no-input]
                                [--log]
briefcase open macOS app: error: unrecognized arguments: -a app1
```
(the `macOS app` part will be platform specific)

### Expected behavior

`briefcase open -a app1` should open *just* app1.

### Screenshots

_No response_

### Environment

- Operating System: All (tested on macOS)
- Python version: All (tested on 3.13)
- Software versions:
  - Briefcase: 0.3.26+


### Logs

```

```


### Additional context

To fix this: look at the parts of `src/briefcase/commands/update.py` handle the `-a/--app` option in `add_options()` and `__call__()`. 

Open does not currently have an `add_options()` method; it will need one to add the `-a` option.

For testing, check the `test_update_app_single` test in `tests/commands/update/test_call.py`; an analogous test will be required for `open`.

There is an existing test for `test_open_single` - this test verifies that you can pass a single app *object*; but there's no testing of passing in an `app_name` via command line arguments.
