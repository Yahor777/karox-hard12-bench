You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Warn on missing `ORDER BY` when using `LIMIT` and `OFFSET`

### Search before asking

- [X] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### Description

Oftentimes it's crucial to use `ORDER BY` with `LIMIT` and `OFFSET` to help guarantee determinism with results (especially when using multiple queries with different offsets). If one forgets to use `ORDER BY` there is a chance the results provided by the query could be duplicative or miss values entirely. This appears in SQL-based database documentation but there often isn't a strict requirement on this.

SQLFluff could lint for the inclusion of `ORDER BY` on detection of `LIMIT` and `OFFSET`. I feel this should be a warning and not an error, perhaps with an option to set it as an error, in order to avoid issues with cases where we truly do want to use `LIMIT` and `OFFSET` without sorting (such as quick samples of data).

### Use case

From the [Postgres docs](https://www.postgresql.org/docs/current/queries-limit.html):
> When using `LIMIT`, it is important to use an `ORDER BY` clause that constrains the result rows into a unique order. Otherwise you will get an unpredictable subset of the query's rows. You might be asking for the tenth through twentieth rows, but tenth through twentieth in what ordering? The ordering is unknown, unless you specified `ORDER BY`.

### Dialect

I imagine there are small variations in dialect here, but I'm not absolutely certain.

### Are you willing to work on and submit a PR to address the issue?

- [X] Yes I am willing to submit a PR!

### Code of Conduct

- [X] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

