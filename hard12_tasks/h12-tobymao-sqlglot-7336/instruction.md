You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

duckdb: Lineage fails with UNION BY NAME / UNION ALL BY NAME

sqlglot fails ungracefully on duckdb's UNION BY NAME / UNION ALL BY NAME.

If UNION BY NAME is not supported, then there should be a clear warning or error when this occurs not simply a list index out of range. Although, I'd prefer it to be supported!

**Fully reproducible code snippet**

Example 1: 
```py
from sqlglot.lineage import lineage 
sql = """
    SELECT a,b FROM table1
    UNION ALL BY NAME
    select a from table2
    """
lineage(column="b", sql=sql, dialect="duckdb")
```
> IndexError: list index out of range

Example 2:
```py
from sqlglot.lineage import lineage 
sql = """
    SELECT a FROM table1
    UNION ALL BY NAME
    select a,b from table2
    """
lineage(column="b", sql=sql, dialect="duckdb")
```
> SqlglotError: Cannot find column 'b' in query.


**Official Documentation**
https://duckdb.org/docs/stable/sql/query_syntax/setops#union-all-by-name

