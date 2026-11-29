# HARD12 task `h12-databricks-dbt-databricks-1326`

| item | value |
|---|---|
| source | https://github.com/databricks/dbt-databricks/pull/1326 |
| issue | #914 (created 2025-01-27) |
| PR created / merged | 2026-02-18 / 2026-02-26 |
| base | `24325a3195171d36972804e545b2ccf967ab575d` |
| image base | `swerebench/sweb.eval.x86_64.databricks_1776_dbt-databricks-1428:latest` |
| F2P / P2P | 1 / 13 |
| test files | tests/unit/test_adapter_capabilities.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
