You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Audit to connectivity dimensions in UXarray Docs and Conventions

### Version

v2026

### How did you install UXarray?

Source

### What happened?

There appears to be dimensions in DIM_NAMES within [ugrid.py](https://github.com/UXARRAY/uxarray/blob/main/uxarray/conventions/ugrid.py) that are not valid, like `n_max_face_edges` and rows within the table on the documentation that seem to need updating [user-guide/representation/connectivity](https://uxarray.readthedocs.io/en/latest/user-guide/representation.html#connectivity).
See comments from @Sevans711 here [https://github.com/UXARRAY/uxarray/pull/1736#issuecomment-5683456255](https://github.com/UXARRAY/uxarray/pull/1736#issuecomment-5683456255)
