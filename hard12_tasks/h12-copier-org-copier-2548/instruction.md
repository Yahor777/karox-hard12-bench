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

