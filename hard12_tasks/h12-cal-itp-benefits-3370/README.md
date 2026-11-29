# HARD12 task `h12-cal-itp-benefits-3370`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3370 |
| issue | #3112 (created 2025-08-21) |
| PR created / merged | 2025-12-05 / 2025-12-16 |
| base | `32af955068b57975aa8604a5d929debf2a6ce424` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 1 / 20 |
| test files | tests/pytest/in_person/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
