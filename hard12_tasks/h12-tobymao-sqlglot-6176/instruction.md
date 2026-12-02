You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Wrong qualification when selecting from CTE if casing does not match exactly

Considering a query where I select from a CTE and the casing matches exactly, when running `qualify` and setting a db, the result is correct.

```python
query = """
    with test as (
        select c1 from t1
    )
    select c1 from test
"""

parsed_query = qualify(
    sqlglot.parse_one(query, dialect="athena"),
    db="db",
)

# WITH "test" AS (
# SELECT
#     "t1"."c1" AS "c1"
# FROM "db"."t1" AS "t1"
# )
# SELECT
# "test"."c1" AS "c1"
# FROM "test" AS "test"
```

However, trying again but with the casing not exactly matching:

```python
query = """
    with tesT as ( -- notice the uppercase T in the CTE alias
        select c1 from t1
    )
    select c1 from test -- CTE name all in lowercase, still valid in case-insensitive dialects like Athena
"""

parsed_query = qualify(
    sqlglot.parse_one(query, dialect="athena"),
    db="db",
)

# WITH "test" AS (
# SELECT
#     "t1"."c1" AS "c1"
# FROM "db"."t1" AS "t1"
# )
# SELECT
# "test"."c1" AS "c1"
# FROM "db"."test" AS "test"
```

Notice that in the second case, the CTE reference `FROM "db"."test"` incorrectly includes the database qualifier, treating it as a table rather than recognizing it as the CTE.

