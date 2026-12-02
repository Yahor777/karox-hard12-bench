# HARD12 task `h12-microsoft-fabric-cicd-844`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/844 |
| issue | #843 (created 2026-03-02) |
| PR created / merged | 2026-03-02 / 2026-03-03 |
| base | `dbac6881026cba65febc5828404efd572cc8d569` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 3 / 37 |
| test files | tests/test_fabric_workspace.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
