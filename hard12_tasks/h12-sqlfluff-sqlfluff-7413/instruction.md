You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Add SARIF output format?

### Search before asking

- [x] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### Description

It would be great if sqlfluff could produce SARIF output (https://sarifweb.azurewebsites.net/), in addition to the currently available output formats. It would then be easy to integrate sqlfluff with other tools that support SARIF.

There is already at least one tool that converts from sqlfluff's JSON output to SARIF, cf. https://github.com/trunk-io/plugins/blob/main/linters/sqlfluff/sqlfluff_to_sarif.py. But having the capability native in sqlfluff would keep my ecosystem neat and tidy :).

### Use case

_No response_

### Dialect

N/A.

### Are you willing to work on and submit a PR to address the issue?

- [ ] Yes I am willing to submit a PR!

### Code of Conduct

- [x] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

