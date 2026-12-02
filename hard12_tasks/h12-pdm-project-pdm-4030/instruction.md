You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

`pdm import` drops PEP 440 epoch from Poetry `^` and `~` upper bounds, writing unsatisfiable specifiers

### Describe the bug

When importing a Poetry `pyproject.toml` whose dependencies use `^` or `~` on a package with a PEP 440 epoch (for example [`javascript`](https://pypi.org/project/javascript/1!1.2.6/), where `poetry add javascript` writes `javascript = "^1!1.2.6"`), `pdm import` drops the `1!` epoch from the computed upper bound and writes `"javascript<2.0.0,>=1!1.2.6"` into `[project].dependencies`.

Because `<2.0.0` in PEP 440 means `<0!2.0.0`, `<2.0.0,>=1!1.2.6` is an empty range that matches no version, and `pdm lock` fails with `ResolutionError: Unable to find a resolution`. The same happens for tilde constraints (`javascript = "~1!1.2.6"` -> `javascript<1.3.0,>=1!1.2.6`) and for non-`1.x` releases under an epoch (`radas = "^1!2.0.1"` -> `radas<2.0.0,>=1!2.0.1`, `pyproject = "^1!0.1.2"` -> `pyproject<2.0.0,>=1!0.1.2`).

### To reproduce

```bash
mkdir /tmp/pdm-epoch-demo && cd /tmp/pdm-epoch-demo
cat > pyproject.toml << 'EOF'
[tool.poetry]
name = "demo"
version = "0.1.0"
description = ""
authors = ["Dev <dev@example.com>"]

[tool.poetry.dependencies]
python = "^3.11"
javascript = "^1!1.2.6"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
EOF

pdm import pyproject.toml
cat pyproject.toml
pdm lock
```

`pdm import` writes:

```toml
dependencies = [
    "javascript<2.0.0,>=1!1.2.6",
]
```

And `pdm lock` fails:

```text
ERROR: Unable to find a resolution for javascript
Please make sure the package name is correct.
[ResolutionError]: Unable to find a resolution
```

### Expected Behavior

`pdm import` should preserve the [PEP 440 version epoch](https://packaging.python.org/en/latest/specifications/version-specifiers/#version-epochs) when computing `^` and `~` upper bounds, matching `poetry-core`: `"javascript<1!2.0.0,>=1!1.2.6"` for `^1!1.2.6` (and `<1!1.3.0,>=1!1.2.6` for `~1!1.2.6`, `<1!3.0.0,>=1!2.0.1` for `^1!2.0.1`, `<1!0.2.0,>=1!0.1.2` for `^1!0.1.2`), so `pdm lock` resolves `javascript 1!1.2.6`.

### Environment Information

```text
PDM version:
  2.29.7
Python Interpreter:
  /tmp/pdm-epoch-demo/.venv/bin/python (3.11)
Project Root:
  /tmp/pdm-epoch-demo
Local Packages:
  /tmp/pdm-epoch-demo/.venv/lib/python3.11/site-packages
{
  "implementation_name": "cpython",
  "implementation_version": "3.11.2",
  "os_name": "posix",
  "platform_machine": "x86_64",
  "platform_release": "6.1.0-56-cloud-amd64",
  "platform_system": "Linux",
  "platform_version": "#1 SMP PREEMPT_DYNAMIC Debian 6.1.192-2 (2026-11-16)",
  "python_full_version": "3.11.2",
  "platform_python_implementation": "CPython",
  "python_version": "3.11",
  "sys_platform": "linux"
}
```

Also reproduced on `main` (`2620903198`, `0.1.dev1+g2620903`).

### Verbose Command Output

```text
$ pdm lock -v
pdm.termui: ======== Start resolving requirements ========
pdm.termui:   javascript<2.0.0,>=1!1.2.6
pdm.termui:   Adding requirement python~=3.11
pdm.termui:   Adding requirement javascript<2.0.0,>=1!1.2.6
ERROR: Unable to find a resolution for javascript
Please make sure the package name is correct.
...
pdm.exceptions.ResolutionError: Unable to find a resolution
```

### Additional Context

In `src/pdm/formats/poetry.py` (lines 58-86), `_caret_upper_bound` and `_tilde_upper_bound` split `version` directly on `.` without separating any `N!` epoch prefix first, so `re.match(r"\d+", part)` on the first segment (such as `"1!1"`, `"1!2"`, or `"1!0"`) reads the epoch `1` as the major version and omits `N!` from the formatted upper bound. (Related: #4005 fixed epoch preservation in `pdm add --save-compatible`.)

### Are you willing to submit a PR to fix this bug?

- [ ] Yes, I would like to submit a PR.

Credit: https://ucsbplse.github.io/

