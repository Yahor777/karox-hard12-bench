You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

use_managed_iceberg warning popping up for projects that don't use iceberg at all

### Describe the bug
dbt projects are seeing the following warning emitted:
```
Use managed Iceberg tables when table_format is iceberg. When this flag is disabled, UniForm is used instead.
You may opt into the new behavior sooner by setting "flags use_managed _iceberg to 'True" in "dbt_project.yml*.
Visit https://docs-getdbt.com/reference/global-configs/behavior-changes for more information.
```
_even when_ their project isn't using iceberg at all.

### Expected behavior
We should suppress this warning if the user isn't using iceberg.

### Additional context
this is the PR that added this flag -> https://github.com/databricks/dbt-databricks/pull/1146
docs here -> https://docs.getdbt.com/reference/global-configs/databricks-changes#use-managed-iceberg
