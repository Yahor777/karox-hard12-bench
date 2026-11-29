You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Leaked Semaphore objects

### Search before asking

- [X] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### What Happened

When running sqlfluff with multiprocessing, I frequently get leaked semaphore warnings when sqlfluff finishes. I haven't identified what causes this exactly, but I'm wondering if it happens when I kill a sqlfluff run and sqlfluff doesn't shut down all the processes it started (eg ctrl+c). 

### Expected Behaviour

No leakage of seamphore objects.

### Observed Behaviour

/usr/local/Cellar/python@3.9/3.9.13_4/Frameworks/Python.framework/Versions/3.9/lib/python3.9/multiprocessing/resource_tracker.py:216: UserWarning: resource_tracker: There appear to be 104 leaked semaphore objects to clean up at shutdown


### How to reproduce

As I mentioned above, I'm not exactly sure what's been triggering this, but my best guess is that I get the warning after this sequence: 
1. start sqlfulff
2. kill sqlfluff with ctrl+c
3. start sqlfluff again
4. sqlfluff finishes successfully and produces this leaked semaphore warning

What i'm not sure of is if the warning is coming from the second successful run, or is a leftover error from the first run. 

### Dialect

Snowflake 

### Version

sqlfluff, version 1.4.1
sqlfluff-templater-dbt 1.4.1


### Configuration

```ini
[sqlfluff]
exclude_rules = L031, L033, L034, L023
select_clause_trailing_comma="forbid"
verbose = 0
nocolor = False
dialect = snowflake
templater = dbt
rules = None
recurse = 0
output_line_length = 120
runaway_limit = 10
ignore_templated_areas = True
encoding = autodetect
processes = 0
# Comma separated list of file extensions to lint.

# NB: This config will only apply in the root folder.
sql_file_exts = .sql,.sql.j2,.dml,.ddl

[sqlfluff:templater:dbt]
# project_dir = .
# profiles_dir = ./profiles/
# profile = snowflake-db

[sqlfluff:indentation]
indented_joins = True
indented_using_on = True
template_blocks_indent = True

[sqlfluff:templater]
unwrap_wrapped_queries = True

[sqlfluff:templater:jinja]
apply_dbt_builtins = True
load_macros_from_path= macros/

[sqlfluff:templater:jinja:macros]
# Macros provided as builtins for dbt projects
dbt_ref = {% macro ref(model_ref) %}{{model_ref}}{% endmacro %}
dbt_source = {% macro source(source_name, table) %}{{source_name}}_{{table}}{% endmacro %}
dbt_config = {% macro config() %}{% for k in kwargs %}{% endfor %}{% endmacro %}
dbt_var = {% macro var(variable, default='') %}item{% endmacro %}
dbt_is_incremental = {% macro is_incremental() %}True{% endmacro %}

# Some rules can be configured directly from the config common to other rules.
[sqlfluff:rules]
tab_space_size = 4
max_line_length = 100
indent_unit = space
# comma_style = leading
allow_scalar = True
single_table_references = consistent
unquoted_identifiers_policy = all

# Some rules have their own specific config.
[sqlfluff:rules:L003]
indent_unit=space

# [sqlfluff:rules:L007]  # Keywords
# operator_new_lines = after

[sqlfluff:layout:type:binary_operator]  # Keywords
line_position = leading

[sqlfluff:layout:type:comma]  # Keywords
line_position = leading

[sqlfluff:rules:L010]  # Keywords
capitalisation_policy = consistent

[sqlfluff:rules:L011]  # Aliasing
aliasing = explicit

[sqlfluff:rules:L012]  # Aliasing
aliasing = explicit

[sqlfluff:rules:L014]  # Unquoted identifiers
unquoted_identifiers_policy = all
extended_capitalisation_policy = upper

[sqlfluff:rules:L016]
ignore_comment_lines = True
maximum_line_length = 120

[sqlfluff:rules:L026]
force_enable = False

[sqlfluff:rules:L028]
force_enable = False

[sqlfluff:rules:L029]  # Keyword identifiers
unquoted_identifiers_policy = aliases
quoted_identifiers_policy = none

[sqlfluff:rules:L030]  # Function names
capitalisation_policy = upper



[sqlfluff:rules:L038]
select_clause_trailing_comma = forbid

[sqlfluff:rules:L040]  # Null & Boolean Literals
capitalisation_policy = consistent

[sqlfluff:rules:L042]
# By default, allow subqueries in from clauses, but not join clauses.
forbid_subquery_in = join

[sqlfluff:rules:L044]

[sqlfluff:rules:L047]  # Consistent syntax to count all rows
prefer_count_1 = False
prefer_count_0 = False

[sqlfluff:rules:L052]  # Semi-colon formatting approach.
semicolon_newline = False
require_final_semicolon = False

[sqlfluff:rules:L054]  # GROUP BY/ORDER BY column references.
group_by_and_order_by_style = explicit
```

### Are you willing to work on and submit a PR to address the issue?

- [X] Yes I am willing to submit a PR!

### Code of Conduct

- [X] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

