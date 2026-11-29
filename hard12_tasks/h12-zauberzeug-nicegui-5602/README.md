# HARD12 task `h12-zauberzeug-nicegui-5602`

| item | value |
|---|---|
| source | https://github.com/zauberzeug/nicegui/pull/5602 |
| issue | #4116 (created 2024-12-17) |
| PR created / merged | 2025-12-23 / 2026-01-15 |
| base | `6e65e307d7d10c9435bfe9dd1be05538cd38d8e4` |
| image base | `swerebench/sweb.eval.x86_64.zauberzeug_1776_nicegui-5914:latest` |
| F2P / P2P | 1 / 3 |
| test files | tests/test_dialog.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
