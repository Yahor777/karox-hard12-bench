# HARD12 task `h12-cal-itp-benefits-3611`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3611 |
| issue | #3533 (created 2026-02-27) |
| PR created / merged | 2026-03-18 / 2026-03-19 |
| base | `c02fcc64d2a3bc34c5bb9395a7106693eb626da5` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 4 / 66 |
| test files | tests/pytest/conftest.py, tests/pytest/core/models/test_transit.py, tests/pytest/core/test_analytics.py, tests/pytest/enrollment/test_analytics.py, tests/pytest/enrollment/test_enrollment.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
