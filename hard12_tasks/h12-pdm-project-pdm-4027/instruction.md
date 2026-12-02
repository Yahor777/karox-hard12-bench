You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`.compat_libs` for Python < 3.10 targets pulls in packaging 26.4 (Requires-Python >=3.10), breaking 3.9 targets again

### Describe the bug

Follow-up to #3838 / #3839.

The fix in #3839 installs `dep-logic<0.7` into `<cache_dir>/.compat_libs` when the target interpreter is older than 3.10. That install runs with the host environment's pip (`BareEnvironment(self.project).pip_command` in `src/pdm/environments/base.py`), i.e. under PDM's own Python (≥3.10). Only `dep-logic` is pinned. Its dependency `packaging>=22` is resolved for the host Python, so Requires-Python is satisfied there, and the newest `packaging` is installed.

`packaging` 26.4 (released 2026-11-23) requires Python >=3.10 and uses `int | str` at module level. With an empty cache, `.compat_libs` now ends up with `dep_logic-0.6.0` + `packaging-26.4`, and `env_spec.py` fails to import under the 3.9 target:

```
  File "<cache_dir>/.compat_libs/packaging/version.py", line 70, in <module>
    LocalType = tuple[int | str, ...]
TypeError: unsupported operand type(s) for |: 'type' and 'type'
[CalledProcessError]: Command '['<project>/.venv/bin/python', '-EsS', '<pdm-venv>/site-packages/pdm/models/in_process/env_spec.py', '<cache_dir>/.compat_libs']' returned non-zero exit status 1.
```

The cache check (`is_compatible`) only looks at the `dep-logic` version, so once a bad `packaging` is in `.compat_libs` it is never replaced. Every fresh cache (e.g. CI) is broken.

### To reproduce

1. Install PDM 2.29.7 under Python ≥ 3.10 (reproduced with 3.13 and 3.14).
2. Use an empty cache: `export PDM_CACHE_DIR=$(mktemp -d)`
3. Create a project:
   ```toml
   [project]
   name = "repro"
   version = "0.1.0"
   requires-python = ">=3.9"
   dependencies = []

   [tool.pdm]
   distribution = false
   ```
4. `pdm use -f /path/to/python3.9`
5. `pdm install` (or `pdm info --env`) → fails with the traceback above.
6. `ls $PDM_CACHE_DIR/.compat_libs` shows `dep_logic-0.6.0.dist-info` and `packaging-26.4.dist-info`.

Installing `packaging<26.4` into `.compat_libs` by hand makes `pdm install` succeed, confirming the cause.

### Expected Behavior

`pdm install` works for a Python 3.9 target, as it did before `packaging` 26.4 was released: the compat libs installed for an old target are importable by that target.

### Environment Information

```
PDM version:
  2.29.7
Python Interpreter:
  <project>/.venv/bin/python (3.9)
Project Root:
  <project>
Local Packages:
  <project>/.venv/lib/python3.9/site-packages
```

`pdm info --env` fails with the same traceback (it is the failing step). Linux x86_64. `src/pdm/environments/base.py` is unchanged between the 2.29.7 tag and `main`.

### Additional Context

Possible fixes (maintainers' call):

- Resolve the compat install for the target interpreter rather than the host, e.g. run pip with the target interpreter, or pass `--python-version <target>` (with `--only-binary=:all:`) so Requires-Python is honoured; or
- also cap `packaging` (`<26.4`) in `compat_versions` and include it in `is_compatible`, so an already-poisoned cache gets repaired.

Workaround: pre-seed the cache with the target interpreter's pip, which honours Requires-Python:

```
python3.9 -m pip install --target "$(pdm config cache_dir)/.compat_libs" "dep-logic<0.7"
```

### Are you willing to submit a PR to fix this bug?

- [ ] Yes, I would like to submit a PR.

