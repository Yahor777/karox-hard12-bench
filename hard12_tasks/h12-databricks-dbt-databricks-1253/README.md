# HARD12 task `h12-databricks-dbt-databricks-1253`

| item | value |
|---|---|
| source | https://github.com/databricks/dbt-databricks/pull/1253 |
| issue | #1234 (created 2025-10-24) |
| PR created / merged | 2025-11-10 / 2025-11-12 |
| base | `715ca308ead3f5507f22c2cc051ec167138423af` |
| image base | `swerebench/sweb.eval.x86_64.databricks_1776_dbt-databricks-1428:latest` |
| F2P / P2P | 6 / 17 |
| test files | tests/unit/test_query_tags.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
