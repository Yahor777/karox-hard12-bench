# HARD12 task `h12-stfc-psyclone-3299`

| item | value |
|---|---|
| source | https://github.com/stfc/PSyclone/pull/3299 |
| issue | #3297 (created 2026-01-23) |
| PR created / merged | 2026-01-24 / 2026-01-27 |
| base | `2dc3b951be00f0ce3c124ff5d4522c378401c766` |
| image base | `swerebench/sweb.eval.x86_64.stfc_1776_psyclone-3093:latest` |
| F2P / P2P | 3 / 328 |
| test files | src/psyclone/tests/domain/common/transformations/kernel_module_inline_trans_test.py, src/psyclone/tests/parse/module_manager_test.py, src/psyclone/tests/psyir/backend/fortran_unsupported_declns_test.py, src/psyclone/tests/psyir/frontend/fparser2_test.py, src/psyclone/tests/psyir/symbols/symbol_table_test.py, src/psyclone/tests/psyir/transformations/inline_trans_test.py, src/psyclone/tests/utilities.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
