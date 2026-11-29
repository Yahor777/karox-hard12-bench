# HARD12 task `h12-cal-itp-benefits-3333`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3333 |
| issue | #2997 (created 2025-07-10) |
| PR created / merged | 2025-11-20 / 2025-11-24 |
| base | `a5f2a8bcfd1f02424403474d21d71a8e96a5ee59` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 3 / 18 |
| test files | tests/pytest/core/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
