# HARD12 task `h12-databricks-dbt-databricks-1414`

| item | value |
|---|---|
| source | https://github.com/databricks/dbt-databricks/pull/1414 |
| issue | #1398 (created 2026-04-14) |
| PR created / merged | 2026-04-21 / 2026-04-27 |
| base | `ff4f80bf35c3945ba69911cb795ab1cb037ae8b4` |
| image base | `swerebench/sweb.eval.x86_64.databricks_1776_dbt-databricks-1428:latest` |
| F2P / P2P | 2 / 8 |
| test files | tests/unit/test_connection_manager.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
