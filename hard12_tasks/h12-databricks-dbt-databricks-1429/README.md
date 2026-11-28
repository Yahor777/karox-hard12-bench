# HARD12 task `h12-databricks-dbt-databricks-1429`

| item | value |
|---|---|
| source | https://github.com/databricks/dbt-databricks/pull/1429 |
| issue | #1266 (created 2025-11-18) |
| PR created / merged | 2026-04-28 / 2026-05-04 |
| base | `a1daff71c6ada8a381372f7371999e92c8ea3218` |
| image base | `swerebench/sweb.eval.x86_64.databricks_1776_dbt-databricks-1428:latest` |
| F2P / P2P | 1 / 79 |
| test files | tests/unit/macros/relations/test_table_macros.py, tests/unit/test_adapter.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
