# HARD12 task `h12-a2aproject-a2a-python-912`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/912 |
| issue | #911 (created 2026-03-27) |
| PR created / merged | 2026-03-27 / 2026-03-27 |
| base | `9cade9bdadfb94f2f857ec2dc302a2c402e7f0ea` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 9 / 58 |
| test files | tests/client/transports/test_jsonrpc_client.py, tests/client/transports/test_rest_client.py, tests/integration/test_stream_generator_cleanup.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
