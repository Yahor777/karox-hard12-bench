You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Pipe operator (`|>`) compilation and verification

The pipe operator (`|>`) is parsed and type-checked but has no codegen or Z3 translation.

**Current behaviour:**
- `vera/smt.py:265` — returns `None` for pipe expressions (Tier 3 fallback, contract not verified)
- `vera/wasm.py:391` — returns `None` for pipe expressions (function skipped with warning)

**Expected behaviour:**
`a |> f` should desugar to `f(a)` during compilation and SMT translation. This is a straightforward syntactic transformation.

**Impact:** Any function using the pipe operator cannot be compiled to WASM or have its contracts verified via Z3.
