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

check-update ignores -a/--answers-file flag

### Describe the problem

The `check-update` subcommand accepts the `-a`/`--answers-file` flag but silently ignores it. The flag value is never forwarded to `get_update_data()` or the underlying `Worker`.

In `_cli.py:482`, `CopierCheckUpdateSubApp.main()` calls:
```python
get_update_data(dst_path=destination_path, use_prereleases=self.prereleases)
```
It does not pass `self.answers_file`.

In `_main.py:1677`, `get_update_data()` creates:
```python
Worker(dst_path=Path(dst_path), use_prereleases=use_prereleases)
```
It does not accept or forward an `answers_file` parameter.

This causes `check-update` to always look for the default `.copier-answers.yml`, even when the template configures `_answers_file` to a different name (e.g. `.copier-answers.yaml`).

### Template

Any template that sets `_answers_file` to a non-default value in `copier.yaml`:
```yaml
_answers_file: ".copier-answers.yaml"
```

### To Reproduce

1. Create a template with `_answers_file: ".copier-answers.yaml"` in `copier.yaml`
2. Apply the template with `copier copy`
3. Run `copier check-update -a .copier-answers.yaml .`
4. Observe error: `Cannot check because cannot obtain old template references from .copier-answers.yml.`

Note the `.yml` in the error — confirming `-a` was ignored.

### Logs

```console
$ copier check-update -a .copier-answers.yaml .
Cannot check because cannot obtain old template references from `.copier-answers.yml`.
```

### Expected behavior

The `-a .copier-answers.yaml` flag should be forwarded to `get_update_data()` and the `Worker`, causing copier to read `.copier-answers.yaml` instead of the default `.copier-answers.yml`.

The `copier update -a .copier-answers.yaml .` command correctly respects the `-a` flag. `check-update` should behave consistently.

### Operating system

macOS

### Operating system distribution and version

macOS 15.4 (darwin 25.3.0)

### Copier version

copier 9.13.1

### Installation method

local build

### Additional context

The `-a` flag is inherited from the `_Subcommand` base class, so it appears in `--help` output for `check-update`. This makes the bug non-obvious — the flag is accepted without error, it just has no effect.

Related closed issues: #876, #1077

