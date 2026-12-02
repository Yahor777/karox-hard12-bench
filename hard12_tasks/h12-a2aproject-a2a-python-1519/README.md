# HARD12 task `h12-a2aproject-a2a-python-1519`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/1519 |
| issue | #1517 (created 2026-11-24) |
| PR created / merged | 2026-11-24 / 2026-11-30 |
| base | `e7d46cdf5d4cb20e2afac9a73a345172cc654220` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 3 / 41 |
| test files | tests/compat/v0_3/test_jsonrpc_transport.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
