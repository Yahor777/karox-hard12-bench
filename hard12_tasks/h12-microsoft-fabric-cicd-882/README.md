# HARD12 task `h12-microsoft-fabric-cicd-882`

| item | value |
|---|---|
| source | https://github.com/microsoft/fabric-cicd/pull/882 |
| issue | #877 (created 2026-03-12) |
| PR created / merged | 2026-03-15 / 2026-03-22 |
| base | `57b3dabcb9ba66b2e95533ac935c72cc2ad84456` |
| image base | `swerebench/sweb.eval.x86_64.microsoft_1776_fabric-cicd-670:latest` |
| F2P / P2P | 17 / 126 |
| test files | tests/test_deploy_with_config.py, tests/test_publish.py, tests/test_response_collection.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
