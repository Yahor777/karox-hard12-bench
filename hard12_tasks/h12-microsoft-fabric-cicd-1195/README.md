# HARD12 task `h12-microsoft-fabric-cicd-1195`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/1195 |
| issue | #1188 (created 2026-11-05) |
| PR created / merged | 2026-11-13 / 2026-11-29 |
| base | `e044d1e1c449a232f6f10a9afda464cbb68aaf5c` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 8 / 86 |
| test files | tests/test_publish.py, tests/test_scoped_orphan_folder_cleanup.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
