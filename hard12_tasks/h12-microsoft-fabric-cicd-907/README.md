# HARD12 task `h12-microsoft-fabric-cicd-907`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/907 |
| issue | #520 (created 2025-08-29) |
| PR created / merged | 2026-03-26 / 2026-03-30 |
| base | `98f095161d964bd482aba55bbf073266138660ce` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 3 / 141 |
| test files | tests/test_deploy_with_config.py, tests/test_fabric_workspace.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
