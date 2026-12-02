# HARD12 task `h12-microsoft-fabric-cicd-550`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/550 |
| issue | #497 (created 2025-08-14) |
| PR created / merged | 2025-09-15 / 2025-09-17 |
| base | `d5e995009f7913fe3cacb82e0c28ed6d01bc4169` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 7 / 1 |
| test files | tests/test_response_collection.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
