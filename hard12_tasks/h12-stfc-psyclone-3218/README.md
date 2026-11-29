# HARD12 task `h12-stfc-psyclone-3218`

| item | value |
|---|---|
| source | https://github.com/stfc/PSyclone/pull/3218 |
| issue | #2705 (created 2024-09-03) |
| PR created / merged | 2025-11-13 / 2025-11-13 |
| base | `99a9bb406dcb7f136d332d23053d81d0152ab35c` |
| image base | `swerebench/sweb.eval.x86_64.stfc_1776_psyclone-3093:latest` |
| F2P / P2P | 2 / 82 |
| test files | src/psyclone/tests/psyir/transformations/inline_trans_test.py, src/psyclone/tests/psyir/transformations/omp_task_transformations_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
