You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

SQLfluff completely breaks query when a SQL comment contains jinja + trailing quotation marks

### Search before asking

- [X] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### What Happened

Formatting a sql query that contains a sql comment that itself contains jinja totally breaks the query if there are quotation marks in the SQL comment adjacent to the jinja

### Expected Behaviour

Ideally, I would expect sqlfluff to ignore jinja altogether if it's in a SQL comment, but at the very least this should break the query

### Observed Behaviour

Some examples (all using bigquery as the dialect; haven't tested with other dialects):
Formatting the following (jinja wrapped in quotes):
```
-- a commen with '{{ some_jinja }}'
SELECT *, FROM table;
```
yields:
```
{{ some_jinja }}'
SELECT *, FROM table;
```
Also happens if there is only a quote _after_ the jinja, e.g.
```
-- a comment with {{ some_jinja }}'
SELECT *, FROM table;
```
yields
```
{{ some_jinja }}'
SELECT *, FROM table;
```
However, if there is only a quote _before_ the jinja, there are no issues, e.g.
```
-- a comment with '{{ some_more_jinja }}
SELECT * FROM table;
```
yields
```
-- a comment with '{{ some_more_jinja }}
SELECT *, FROM table;
```



### How to reproduce

Just run any of the examples through sqlfluff with the default config, using single quotes, double quotes, or backticks.

### Dialect

bigquery

### Version

same behavior on 3.0.2 and 3.2.0

### Configuration

Defaults; no custom config

### Are you willing to work on and submit a PR to address the issue?

- [ ] Yes I am willing to submit a PR!

### Code of Conduct

- [X] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

