You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Relation type no longer supports external - fails dbt utils

### Describe the bug

When using the [dbt utils get_relations_by_pattern(...) macro](https://github.com/dbt-labs/dbt-utils/blob/main/macros/sql/get_relations_by_pattern.sql) we encounter the error

```python
Field "type" of type Optional[DatabricksRelationType] in DatabricksRelation has invalid value 'external'
```

This seems to be caused by the recent removal of `external` as a relation type [here](https://github.com/databricks/dbt-databricks/pull/1095/files#diff-75ec6b4e51302877279b4b053433086277102b690aa1596f826f495c73f1995bR40-R51) when the relation type and table type were split into 2 different enums

### Steps To Reproduce
1. Run `dbt_utils.get_relations_by_pattern(...)` on any set of tables that includes an external table. Try it on the `system.information_schema` schema as everyone should have that and (for some reason) many tables there are external
2. Witness error

### Expected behavior
Macro should produce no errors

### System information
```
Core:
  - installed: 1.10.11
  - latest:    1.10.13 - Update available!

  Your version of dbt-core is out of date!
  You can find instructions for upgrading here:
  https://docs.getdbt.com/docs/installation

Plugins:
  - databricks: 1.10.12 - Update available!
  - spark:      1.9.3   - Up to date!

  At least one plugin is out of date with dbt-core.
  You can find instructions for upgrading here:
  https://docs.getdbt.com/docs/installation
```

**The operating system you're using:**
`Macos 26.0.1 (25A362)`

**The output of `python --version`:**
`Python 3.13.8`

### Additional context

I know not all adapters are going to support all dbt packages but dbt utils is a pretty core one (would even consider it to be std lib as far as dbt goes). Especially in the case where something was supported, used extensively, but now seems to be unintentionally broken.

