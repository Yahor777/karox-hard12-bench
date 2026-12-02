You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

OpenCL C input refuses get_global_id(1u) and other work-item queries whose dimension has a u suffix or a cast

OpenCL C input maps `get_global_id(1)` to `gl_GlobalInvocationID.y`, but refuses the same call when the dimension is written `1u` or `(uint)1`. Both are valid OpenCL C and clang accepts them.

Reproducer (main 7fdc5af18):

```c
__kernel __attribute__((reqd_work_group_size(1, 1, 1))) void probe(__global const int* iin, __global float* outp) {
    uint i = get_global_id(0);
    outp[i] = (float)(get_global_id(1u));
}
```

```python
import crosstl
crosstl.translate("probe.cl", backend="cgl")      # outp[i] = f32(get_global_id(1u));
crosstl.translate("probe.cl", backend="directx")  # UndeclaredFunctionError: function 'get_global_id' is not declared ...
```

With `get_global_id(1)` the import is `outp[i] = f32(gl_GlobalInvocationID.y);` and the HLSL reads `dispatchThreadID.y`.

| Dimension argument | Result |
|---|---|
| `1` | `gl_GlobalInvocationID.y` |
| `1u`, `0u` | refused |
| `(uint)1` | refused |

The same happens for `get_local_id`, `get_group_id`, `get_local_size`, `get_num_groups` and `get_global_size`.

Cause: `opencl_dimension_component` in `crosstl/backend/OpenCL/OpenCLCrossGLCodeGen.py` (around line 1820) accepts only an `int` or a string made of digits. `"1u".isdigit()` is false, so `format_opencl_builtin_call` copies the call unchanged and the CrossGL parser later reports an undeclared function.

Expected: a constant dimension 0, 1 or 2 maps to the `.x`, `.y` or `.z` component whether it has a `u`/`U` suffix or an integer cast. Any other value should keep the current behavior.

Coverage: the OpenCL C input row probes these six queries with the dimension `1u` (`tools/coverage/dialect.py`, `one = "1u"`), so all six are listed as refused in #2832. Fixing this should move them to supported.

A fix needs a test under `tests/test_backend/test_OpenCL/` that imports each of the six queries with `1u` and with `(uint)1`, and checks the component in the CrossGL output.

Checked with Apple clang 21.0.0 (`-x cl -cl-std=CL2.0 -fsyntax-only`), which accepts every variant above.

Related: #2832 (OpenCL C input coverage). Runtime dimensions and the work-item queries that have no mapping at all are #4820.

