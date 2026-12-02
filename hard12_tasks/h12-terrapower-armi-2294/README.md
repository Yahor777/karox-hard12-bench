# HARD12 task `h12-terrapower-armi-2294`

| item | value |
|---|---|
| source | https://github.com/terrapower/armi/pull/2294 |
| issue | #2293 (created 2025-09-21) |
| PR created / merged | 2025-09-21 / 2025-09-23 |
| base | `8f268e4afd996536afbadfc1d3523dd75e7638a5` |
| image base | `swerebench/sweb.eval.x86_64.terrapower_1776_armi-2285:latest` |
| F2P / P2P | 2 / 17 |
| test files | armi/bookkeeping/db/tests/test_databaseInterface.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
