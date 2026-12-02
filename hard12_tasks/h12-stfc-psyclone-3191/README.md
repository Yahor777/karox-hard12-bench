# HARD12 task `h12-stfc-psyclone-3191`

| item | value |
|---|---|
| source | https://github.com/stfc/PSyclone/pull/3191 |
| issue | #3189 (created 2025-10-14) |
| PR created / merged | 2025-10-16 / 2025-11-03 |
| base | `761be74605250562c032af1212eec6821022e168` |
| image base | `swerebench/sweb.eval.x86_64.stfc_1776_psyclone-3093:latest` |
| F2P / P2P | 4 / 296 |
| test files | src/psyclone/tests/core/symbolic_maths_test.py, src/psyclone/tests/psyir/backend/sympy_writer_test.py, src/psyclone/tests/psyir/frontend/sympy_reader_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
