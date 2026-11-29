You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

No column-level lineage for T-SQL MERGE statement

**Describe the bug**
Column-level lineage does not identify tables within sub-queries used in the USING part of a MERGE statement (T-SQL)

**SQL**
```sql
MERGE INTO s1.table_target AS T 
USING (
    SELECT
        src.key_col    AS key_col
        ,src.col1       AS col1
    FROM  s1.table_source AS  src
) AS S 

    ON T.key_col  = S.key_col
WHEN NOT MATCHED 
THEN INSERT (       
    col1
)
VALUES (
    S.col1  
)
```

**To Reproduce**
Web UI (Web User Interface):
![image](https://github.com/reata/sqllineage/assets/6275663/aff31162-25e1-403e-b145-4b1694e6a729)


**Expected behavior**
The graph should also show lineage from `S` (alias) to `s1.table_target`


