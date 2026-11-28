# HARD12 task `h12-cal-itp-benefits-3617`

| item | value |
|---|---|
| source | https://github.com/cal-itp/benefits/pull/3617 |
| issue | #3536 (created 2026-02-27) |
| PR created / merged | 2026-03-19 / 2026-03-24 |
| base | `7c70016a161658c72188e95c8299783b95db17c3` |
| image base | `swerebench/sweb.eval.x86_64.cal-itp_1776_benefits-3330:latest` |
| F2P / P2P | 2 / 20 |
| test files | tests/pytest/eligibility/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
