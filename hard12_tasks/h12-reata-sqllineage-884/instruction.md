You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Alias after PIVOT/UNPIVOT or snowflake AT/BEFORE/CHANGES is read as a table in column lineage

**Describe the bug**

When a table in the FROM clause is followed by a table operator and then an alias, columns qualified by that alias are attributed to a table named after the alias, `<default>.u`, which does not exist. This covers PIVOT and UNPIVOT (snowflake, bigquery, databricks, sparksql, duckdb, oracle, redshift, tsql) and snowflake time travel (`AT`, `BEFORE`, `CHANGES`). Table lineage is right; column lineage points at the phantom table.

The same columns without the qualifier resolve to `tab2` as expected, and so does an alias written before the operator (`FROM tab2 AS t AT(...)`).

**SQL**

UNPIVOT (any of the dialects above):

```sql
INSERT INTO tab1
SELECT u.id, u.quarter, u.sales
FROM tab2 UNPIVOT (sales FOR quarter IN (q1, q2)) AS u
```

Snowflake time travel, taken from the example in https://docs.snowflake.com/en/sql-reference/constructs/at-before:

```sql
INSERT INTO tab1
SELECT oldt.id, newt.name
FROM tab2 AT(STATEMENT => '8e5d0ca9-005e-44e6-b858-a8f5b37c5726') oldt
FULL OUTER JOIN tab2 newt ON oldt.id = newt.id
WHERE oldt.id IS NULL OR newt.id IS NULL
```

**To Reproduce**

```shell
sqllineage -f test.sql --dialect=snowflake -l column
```

```
<default>.tab1.id <- <default>.u.id
<default>.tab1.quarter <- <default>.u.quarter
<default>.tab1.sales <- <default>.u.sales
```

```shell
sqllineage -f test2.sql --dialect=snowflake -l column
```

```
<default>.tab1.id <- <default>.oldt.id
<default>.tab1.name <- <default>.tab2.name
```

The same happens with `PIVOT (...) AS p`, with an alias after `BEFORE(...)` or `CHANGES(...) AT(...)`, and when the pivoted dataset is a subquery or CTE (`FROM (SELECT ...) sq UNPIVOT (...) AS u`).

**Expected behavior**

The alias after the operator refers to the dataset the operator is applied to, so `u.id` and `oldt.id` come from `tab2`, the same as the unqualified columns do today:

```
<default>.tab1.id <- <default>.tab2.id
<default>.tab1.quarter <- <default>.tab2.quarter
<default>.tab1.sales <- <default>.tab2.sales
```

```
<default>.tab1.id <- <default>.tab2.id
<default>.tab1.name <- <default>.tab2.name
```

**Python version (available via `python --version`)**
 - 3.11.15

**SQLLineage version (available via `sqllineage --version`):**
 - 1.5.9 (master at 11b27a0), sqlfluff 4.5.0

**Additional context**

`<default>.u` and `<default>.oldt` are not among the source tables, so the column lineage graph gets a table node that has no table lineage behind it.

