# HARD12 task `h12-sqlfluff-sqlfluff-7373`

| item | value |
|---|---|
| source | https://github.com/sqlfluff/sqlfluff/pull/7373 |
| issue | #7318 (created 2025-12-16) |
| PR created / merged | 2026-01-17 / 2026-01-24 |
| base | `985ad02cbc2a626d47efcf64f0c8573e75ce11e8` |
| image base | `swerebench/sweb.eval.x86_64.sqlfluff_1776_sqlfluff-7622:latest` |
| F2P / P2P | 3 / 102 |
| test files | test/core/config/ini_test.py, test/core/templaters/jinja_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
