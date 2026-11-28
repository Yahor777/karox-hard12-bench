You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Optimizing LATERAL VIEW EXPLODE on ARRAY<STRUCT> returns OptimizeError on field access on the generated alias

**Before you file an issue**
Verified issue exist on v30.6.0

Also validated that the example sql is runnable in Spark:
```
WITH my_table AS (
  SELECT ARRAY(NAMED_STRUCT('name', 'alice'), NAMED_STRUCT('name', 'bob')) AS items
)

SELECT ci.name
FROM my_table
LATERAL VIEW EXPLODE(items) ci AS ci;
```

**Fully reproducible code snippet**
```
  import sqlglot
  from sqlglot.optimizer import optimize

  sql = """
  SELECT ci.name
  FROM my_table
  LATERAL VIEW EXPLODE(items) ci AS ci
  """

  schema = {"my_table": {"items": "ARRAY<STRUCT<name:STRING>>"}}

  optimize(sql, schema=schema, dialect="spark")
  # sqlglot.errors.OptimizeError: Unknown column: name
```


