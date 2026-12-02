# HARD12 task `h12-zauberzeug-nicegui-6544`

| item | value |
|---|---|
| source | https://github.com/zauberzeug/nicegui/pull/6544 |
| issue | #6541 (created 2026-11-30) |
| PR created / merged | 2026-11-30 / 2026-12-01 |
| base | `91d30b5b0503200fbf571f7871ac61ead3673734` |
| image base | `swerebench/sweb.eval.x86_64.zauberzeug_1776_nicegui-5914:latest` |
| F2P / P2P | 1 / 1 |
| test files | tests/test_outbox.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
