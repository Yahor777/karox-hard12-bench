# HARD12 task `h12-aallan-vera-473`

| item | value |
|---|---|
| source | https://github.com/aallan/vera/pull/473 |
| issue | #464 (created 2026-04-16) |
| PR created / merged | 2026-04-16 / 2026-04-16 |
| base | `b3696e09797425e10f095e8cc9b5d0d52be2486a` |
| image base | `swerebench/sweb.eval.x86_64.aallan_1776_vera-662_interface:latest` |
| F2P / P2P | 3 / 859 |
| test files | tests/test_codegen.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
