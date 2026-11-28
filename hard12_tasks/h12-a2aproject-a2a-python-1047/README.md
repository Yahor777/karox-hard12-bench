# HARD12 task `h12-a2aproject-a2a-python-1047`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/1047 |
| issue | #1045 (created 2026-05-04) |
| PR created / merged | 2026-05-05 / 2026-05-06 |
| base | `1af905043cfe9a143dc5aa4ffd72c611f17a41dd` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 1 / 52 |
| test files | tests/server/request_handlers/test_default_request_handler_v2.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
