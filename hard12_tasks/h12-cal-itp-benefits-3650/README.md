# HARD12 task `h12-cal-itp-benefits-3650`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3650 |
| issue | #3524 (created 2026-02-26) |
| PR created / merged | 2026-04-08 / 2026-04-13 |
| base | `7657f9e0c7c5f32491fd3a0a9cf9275781db6f44` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 16 / 20 |
| test files | tests/pytest/conftest.py, tests/pytest/enrollment_switchio/test_enrollment.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
