# HARD12 task `h12-zauberzeug-nicegui-4571`

| item | value |
|---|---|
| source | https://github.com/zauberzeug/nicegui/pull/4571 |
| issue | #3410 (created 2024-07-28) |
| PR created / merged | 2025-04-05 / 2025-11-12 |
| base | `9555de9d6ae28aa89c86091b6b68da3daabb7e32` |
| image base | `swerebench/sweb.eval.x86_64.zauberzeug_1776_nicegui-5914:latest` |
| F2P / P2P | 2 / 0 |
| test files | tests/test_socketio_too_long.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
