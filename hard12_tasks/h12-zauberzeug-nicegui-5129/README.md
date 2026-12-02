# HARD12 task `h12-zauberzeug-nicegui-5129`

| item | value |
|---|---|
| source | https://github.com/zauberzeug/nicegui/pull/5129 |
| issue | #4980 (created 2025-07-24) |
| PR created / merged | 2025-09-11 / 2025-09-30 |
| base | `ffac9971c59e4ce68a65219d9e7813561a59de98` |
| image base | `swerebench/sweb.eval.x86_64.zauberzeug_1776_nicegui-5914:latest` |
| F2P / P2P | 1 / 4 |
| test files | tests/test_run.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
