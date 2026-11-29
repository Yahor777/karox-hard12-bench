# HARD12 task `h12-databricks-dbt-databricks-1273`

| item | value |
|---|---|
| source | https://github.com/databricks/dbt-databricks/pull/1273 |
| issue | #1234 (created 2025-10-24) |
| PR created / merged | 2025-11-25 / 2025-11-26 |
| base | `bfcb5c7c7714e97e67023119f674d2938b04acb0` |
| image base | `swerebench/sweb.eval.x86_64.databricks_1776_dbt-databricks-1428:latest` |
| F2P / P2P | 5 / 23 |
| test files | tests/unit/test_query_tags.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
