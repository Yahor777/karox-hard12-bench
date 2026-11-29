You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

sqlglot started doing unnecessary casts to DATE when transpiling to duckdb

Appeared when upgrading from 28.5.0 to 28.6.0

```
>>> import sqlglot
>>> sqlglot.parse_one("DATE_TRUNC('WEEK', CURRENT_DATE)", "snowflake")
TimestampTrunc(
  this=CurrentDate(),
  unit=Var(this=WEEK),
  input_type_preserved=True)
>>> sqlglot.parse_one("DATE_TRUNC('WEEK', CURRENT_DATE)", "snowflake").sql("duckdb")
"CAST(DATE_TRUNC('WEEK', CURRENT_DATE) AS DATE)"
>>>
```

It's not a major issue, but the cast to DATE is redundant in this case.
