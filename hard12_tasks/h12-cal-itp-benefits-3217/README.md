# HARD12 task `h12-cal-itp-benefits-3217`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3217 |
| issue | #3125 (created 2025-08-28) |
| PR created / merged | 2025-10-06 / 2025-10-29 |
| base | `406427eee12e320c2e69d4efd81875c2d4c9c685` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 23 / 0 |
| test files | tests/pytest/core/test_forms.py, tests/pytest/core/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
