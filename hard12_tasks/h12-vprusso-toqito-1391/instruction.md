You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ensure error is raised for invalid parameters in `partial_trace`

currently, `partial_trace` does not explicitly validate:
that `input_mat` is square.
that `np.prod(dim)` equals the matrix dimension.
that `sys` indices are within valid subsystem bounds.

in some cases, invalid inputs lead to `NumPy` `IndexError` or unintended behavior rather than a clear `ValueError`.
i propose adding explicit validation checks along with corresponding unit tests for invalid inputs.
