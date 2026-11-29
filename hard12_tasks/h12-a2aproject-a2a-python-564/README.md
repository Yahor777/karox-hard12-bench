# HARD12 task `h12-a2aproject-a2a-python-564`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/564 |
| issue | #504 (created 2025-10-13) |
| PR created / merged | 2025-11-24 / 2025-11-25 |
| base | `213d9f8754ae2762e8365ddd3ed9f08211563273` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 2 / 35 |
| test files | tests/client/transports/test_jsonrpc_client.py, tests/client/transports/test_rest_client.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
