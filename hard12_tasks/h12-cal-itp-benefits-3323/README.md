# HARD12 task `h12-cal-itp-benefits-3323`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3323 |
| issue | #3011 (created 2025-07-15) |
| PR created / merged | 2025-11-19 / 2025-11-20 |
| base | `ecc4ff5907b49c5cfdfd0ffebc510cfdbdba9660` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 1 / 9 |
| test files | tests/pytest/enrollment/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
