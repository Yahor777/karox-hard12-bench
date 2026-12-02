You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Reading m.matrices before solve() leaves a stale constraint label index after sanitize_infinities, so the solution lookup fails (IndexError)

> Note: this issue was written by AI (Claude). The example below was run and reproduced, see versions.

### Version Checks (indicate both or one)

- [x] I have confirmed this bug exists on the lastest [release](https://github.com/pypsa/linopy/releases) of Linopy.
- [x] I have confirmed this bug exists on the current [`master`](https://github.com/pypsa/linopy/tree/master) branch of Linopy.

### Issue Description

If `m.matrices` is read before `m.solve()`, a direct-API solve fails when retrieving the solution if some rows have an infinite RHS that `solve()` masks out (`<= inf` / `>= -inf`).

Cause (as far as I can tell): reading `m.matrices` builds and caches `m.constraints.label_index`. `solve()` then calls `Constraints.sanitize_infinities()` (and `sanitize_zeros()`), which masks rows in place but does not call `_invalidate_label_position_index()`. The solver gets the sanitized matrix (4 rows below), while `_clabels` still comes from the stale index (6 rows), so `_solution_from_labels` fails.

Found on a large PyPSA model with Gurobi `io_api="direct"` (557,072 rows sent vs. 557,648 cached labels). Same error with HiGHS below. Workaround: call `m.constraints.sanitize_zeros()` and `m.constraints.sanitize_infinities()` before reading `m.matrices`.

### Reproducible Example

```python
import numpy as np
import linopy

m = linopy.Model()
x = m.add_variables(lower=0, coords=[range(3)], name="x")
m.add_constraints(x <= np.array([np.inf, 5.0, np.inf]), name="up")
m.add_constraints(x >= 1, name="lo")
m.add_objective(x.sum())

m.matrices.A
m.solve("highs", io_api="direct")
```

```
  File ".../linopy/solvers.py", line 2183, in get_solver_solution
  File ".../linopy/solvers.py", line 140, in _solution_from_labels
  File ".../linopy/common.py", line 1282, in values_to_lookup_array
IndexError: boolean index did not match indexed array along axis 0; size of axis is 4 but size of corresponding boolean axis is 6
```

Without the `m.matrices.A` line, the solve succeeds and `m.constraints["lo"].dual` is `[1, 1, 1]`.

### Expected Behavior

Reading `m.matrices` has no side effect on a later solve. Possible fix: `Constraints.sanitize_infinities()` / `sanitize_zeros()` (or the per-constraint versions) invalidate the label index.

### Installed Versions

<details>

linopy 0.10.1 (also master at cfedd1e), highspy 1.15.1, numpy 2.4.6, xarray 2026.2.0, scipy 1.18.1, Python 3.12.15, Linux

</details>

