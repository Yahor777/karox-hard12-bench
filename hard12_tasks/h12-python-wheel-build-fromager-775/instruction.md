You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

project_override breaks when a package is listed multiple times with different extras

The `project_override` feature to patch `pyproject.toml` breaks when a requirement is listed multiple times.

## Example

`opencv-python-headless 4.12.0.88` has `build-system.requires`

```yaml
requires = [
  "numpy<2.0; python_version<'3.9'",
  "numpy==2.0.2; python_version>='3.9' and python_version<'3.13'",
  "numpy==2.1.3; python_version=='3.13'",
  "packaging",
  "pip",
  "scikit-build>=0.14.0",
  "setuptools==59.2.0; python_version<'3.12'",
  "setuptools<70.0.0; python_version>='3.12'",
]
```

Fromager modifies this to:

```yaml
requires = ["numpy==2.1.3; python_version == \"3.13\"", "packaging", "pip", "scikit-build>=0.14.0", "setuptools"]
```

Note that the `numpy` pins for Python < 3.9 and for Python 3.9 to <3.13 have been removed.
