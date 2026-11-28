You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ValueError when parsing pre-release Pydantic versions

When using a pre-release version of Pydantic, Cyclopts throws a `ValueError` during argument parsing. The current version check splits the version string by `.` and attempts to cast all parts to integers, which fails on beta/alpha tags (e.g., `0b2`).

#### Error Message
```
ValueError: invalid literal for int() with base 10: '0b2'
```

#### Source Location
https://github.com/BrianPugh/cyclopts/blob/b6dd9d8b2ef48e7954afbb661372a2ec7863851d/cyclopts/argument/_argument.py#L792
