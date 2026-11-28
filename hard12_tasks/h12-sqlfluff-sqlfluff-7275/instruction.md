You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Make pytest an optional dependency

### Search before asking

- [x] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### Description

We use sqlfluff as a production library to lint our queries are runtime. 

We're surprised to find that sqlfluff brings pytest as a dependency when it is installed. `pytest` should only be available as dependency in test code, not production code.

I understand sqlfluff uses pytest to bring some testing capacity, should it then be added as an optional/extra dependency? Then you can do `pip install sqlfluff[pytest]` or `pip install sqlfluff[test]` to pick it up, in test only?



### Use case

_No response_

### Dialect

NA

### Are you willing to work on and submit a PR to address the issue?

- [ ] Yes I am willing to submit a PR!

### Code of Conduct

- [x] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

