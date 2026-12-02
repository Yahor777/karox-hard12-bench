# HARD12 task `h12-microsoft-fabric-cicd-1205`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/1205 |
| issue | #1202 (created 2026-11-30) |
| PR created / merged | 2026-11-30 / 2026-12-01 |
| base | `b62b300aced634f6dc2ed9189199e840f2272ffa` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 2 / 114 |
| test files | tests/test_publish.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
