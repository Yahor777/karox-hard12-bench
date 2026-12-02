You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Simpler transpiling of SET statements from snowflake to duckdb

In duckdb, the equivalent of a `SET` snowflake statement for a variable is `SET VARIABLE`.
When parsing SET statements from snowflake they are parsed without the "VARIABLE" marking, which does not allow direct transpiling to duckdb (it requires adjusting the AST first):

```
>>> parseset = sqlglot.parse_one("SET a = 1", "snowflake")
>>> parseset
Set(
  expressions=[
    SetItem(
      this=EQ(
        this=Column(
          this=Identifier(this=a, quoted=False)),
        expression=Literal(this=1, is_string=False)))],
  unset=False,
  tag=False)
```

```
>>> parseset = sqlglot.parse_one("SET VARIABLE a = 1", "duckdb")
>>> parseset
Set(
  expressions=[
    SetItem(
      this=EQ(
        this=Column(
          this=Identifier(this=a, quoted=False)),
        expression=Literal(this=1, is_string=False)),
      kind=VARIABLE)],
  unset=False,
  tag=False)
```

It would be great if the parsing from snowflake would automatically set "kind" as "VARIABLE" or otherwise would allow this as an option, without explicit need to change the AST.

