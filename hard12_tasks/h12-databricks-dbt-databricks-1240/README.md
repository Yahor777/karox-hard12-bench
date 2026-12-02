# HARD12 task `h12-databricks-dbt-databricks-1240`

| item | value |
|---|---|
| source | https://github.com/databricks/dbt-databricks/pull/1240 |
| issue | #1230 (created 2025-10-22) |
| PR created / merged | 2025-10-28 / 2025-10-28 |
| base | `4263d90efec50c8c4fc5f933cdd7ecff115bc6b3` |
| image base | `swerebench/sweb.eval.x86_64.databricks_1776_dbt-databricks-1428:latest` |
| F2P / P2P | 3 / 35 |
| test files | tests/unit/test_relation.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
