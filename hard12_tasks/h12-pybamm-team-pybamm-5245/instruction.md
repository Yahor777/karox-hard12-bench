You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Bug]: latexify issue while displaying lithium plating equations

### PyBaMM Version

24.1

### Python Version

3.10.13

### Describe the bug

Gives error when try to display model with lithium plating option.
```bash
KeyError: 'min'
```

### Steps to Reproduce

```python
import pybamm
model = pybamm.lithium_ion.SPM(
                            options={
                                "lithium plating": "irreversible"
                                }
                            )
model.latexify()
```

### Relevant log output

_No response_
