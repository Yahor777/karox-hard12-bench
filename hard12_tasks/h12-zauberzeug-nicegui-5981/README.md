# HARD12 task `h12-zauberzeug-nicegui-5981`

| item | value |
|---|---|
| source | https://github.com/zauberzeug/nicegui/pull/5981 |
| issue | #5979 (created 2026-04-23) |
| PR created / merged | 2026-04-23 / 2026-04-24 |
| base | `5cdd5b07d286263275a162e775b7ac0ec344bcda` |
| image base | `swerebench/sweb.eval.x86_64.zauberzeug_1776_nicegui-5914:latest` |
| F2P / P2P | 1 / 1 |
| test files | tests/test_run_with.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
