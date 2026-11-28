You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Parallelise template rendering

### Search before asking

- [X] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### Description

Currently templates are rendered one after another, on a single thread - even when running `sqlfluff` with parallelism configured. If rendering is stuck waiting on IO this leads to `sqlfluff` under-utilising the CPU and taking much longer to run than necessary.

### Use case

I have a dbt project that has a large number of models which run queries to get metadata about source database tables. Running `dbt compile` takes a few seconds since all those queries run concurrently (we set a high max connection count) - but `sqlfluff` takes up to 4 minutes to run since it runs those queries one by one.

### Dialect

N/A

### Are you willing to work on and submit a PR to address the issue?

- [X] Yes I am willing to submit a PR! (with the caveat that I've never contributed to dbt or SQLFluff before, so might need some support)

### Code of Conduct

- [X] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

