# HARD12 task `h12-cal-itp-benefits-3235`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3235 |
| issue | #3108 (created 2025-08-21) |
| PR created / merged | 2025-10-09 / 2025-10-10 |
| base | `8ff48ba3e37f703e6d62ba8fe812e5ed3cb220e0` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 24 / 0 |
| test files | tests/pytest/in_person/test_mixins.py, tests/pytest/in_person/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
