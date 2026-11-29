You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Backticks and Jinja templater error in bigquery table reference

### Search before asking

- [x] I searched the [issues](https://github.com/sqlfluff/sqlfluff/issues) and found no similar issues.


### What Happened

When using backticks and jinja templated variable, the first backtick is removed along with some charactes in table reference (dot, words, etc ..)

### Expected Behaviour

The backtick should not be removed and the table reference syntax either.

### Observed Behaviour

When applying sqlfluff fix and there are some changes to do in a file containing backtics along with templated variable (Jinja), the backticks and some characters disappear. 
This behaviour only appear when there are some changes to fix in the file, if no rule are broken, the fix don't change the table reference.

### How to reproduce

1. Create a test/sql file with a linting error in it eg:

> SELECT * from \`{{ namespace.projectname }}.{{ namespace.env }}_test.test_table\`

2. Run sqlfluff fix test.sql 

3. You should now see this file 

> SELECT * FROM {{ namespace.projectname }}{{ namespace.env }}_test.test_table`


Which is now incorrect. The dot is removed and the first backtic is missing.

### Dialect

Dialect: Bigquery


### Version

3.5.0

### Configuration

[sqlfluff]
dialect = bigquery
templater = jinja
sql_file_exts = .sql
max_line_length = 0

exclude_rules = RF01, RF02, RF04, L014, L032, CV12, CV10, AM08, AL09

[sqlfluff:indentation]
indented_joins = False
indented_using_on = True
template_blocks_indent = False

[sqlfluff:rules:capitalisation.keywords]
capitalisation_policy = upper
[sqlfluff:rules:capitalisation.functions]
extended_capitalisation_policy = upper
[sqlfluff:rules:capitalisation.literals]
capitalisation_policy = upper
[sqlfluff:rules:capitalisation.types]
extended_capitalisation_policy = upper

[sqlfluff:rules]
ignore_templated_sections = true

[sqlfluff:templater]
unwrap_wrapped_queries = True

[sqlfluff:templater:jinja]
apply_dbt_builtins = True



[sqlfluff:templater:jinja:context]
namespace.projectname=test
namespace.env=prep


### Are you willing to work on and submit a PR to address the issue?

- [ ] Yes I am willing to submit a PR!

### Code of Conduct

- [x] I agree to follow this project's [Code of Conduct](https://github.com/sqlfluff/sqlfluff/blob/main/CODE_OF_CONDUCT.md)

