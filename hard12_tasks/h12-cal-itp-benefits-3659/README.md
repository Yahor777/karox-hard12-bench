# HARD12 task `h12-cal-itp-benefits-3659`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3659 |
| issue | #3560 (created 2026-03-06) |
| PR created / merged | 2026-04-16 / 2026-04-27 |
| base | `6fea1aca37dfcd0dc6e65505a53b48ef695cff13` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 6 / 9 |
| test files | tests/pytest/conftest.py, tests/pytest/core/admin/test_forms.py, tests/pytest/enrollment_switchio/test_models.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
