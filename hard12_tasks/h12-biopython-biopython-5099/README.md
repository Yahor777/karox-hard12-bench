# HARD12 task `h12-biopython-biopython-5099`

| item | value |
|---|---|
| source | https://github.com/biopython/biopython/pull/5099 |
| issue | #5073 (created 2025-09-23) |
| PR created / merged | 2025-11-07 / 2025-11-17 |
| base | `4b6b4074a21299d67e1c155a33426d02e20a72c3` |
| image base | `swerebench/sweb.eval.x86_64.biopython_1776_biopython-5041:latest` |
| F2P / P2P | 4 / 4 |
| test files | Tests/test_ExPASy.py, Tests/test_ExPASy_offline.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
