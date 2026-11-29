# HARD12 task `h12-microsoft-fabric-cicd-733`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/733 |
| issue | #704 (created 2026-01-05) |
| PR created / merged | 2026-01-14 / 2026-01-21 |
| base | `877f7c1ec972b26fa384d1fcb9843d8539de874f` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 2 / 33 |
| test files | tests/test_fabric_workspace.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
