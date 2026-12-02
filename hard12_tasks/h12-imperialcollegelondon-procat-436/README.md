# HARD12 task `h12-imperialcollegelondon-procat-436`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/436 |
| issue | #427 (created 2025-10-22) |
| PR created / merged | 2025-10-23 / 2025-11-05 |
| base | `3a3820593772814febab78a7f841613b94fdd23b` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 4 / 28 |
| test files | tests/conftest.py, tests/main/test_views.py, tests/main/view_utils.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
