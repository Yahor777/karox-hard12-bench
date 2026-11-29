# HARD12 task `h12-cal-itp-benefits-3377`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3377 |
| issue | #3372 (created 2025-12-08) |
| PR created / merged | 2025-12-10 / 2025-12-11 |
| base | `62c7f68e7d3d93a6ab807210c60c4584fbf997d4` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 1 / 21 |
| test files | tests/pytest/core/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
