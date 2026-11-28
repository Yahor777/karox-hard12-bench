You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ux.open_dataset and other functions failing with xarray==2026.4.0

### Version

main

### How did you install UXarray?

Source

### What happened?

Uxarray constructors are now failing with `TypeError('Passing a Dataset as `data_vars` to the Dataset constructor is not supported. Use `ds.copy()` to create a copy of a Dataset.')` . Due to https://github.com/pydata/xarray/pull/11139 in https://github.com/pydata/xarray/releases/tag/v2026.04.0

### What did you expect to happen?

No failures

### Can you provide a MCVE to repoduce the bug?

You can use the test suite in this project
