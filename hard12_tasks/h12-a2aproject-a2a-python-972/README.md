# HARD12 task `h12-a2aproject-a2a-python-972`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/972 |
| issue | #961 (created 2026-04-10) |
| PR created / merged | 2026-04-15 / 2026-04-15 |
| base | `0bfec889db2f500410b0214cb826a8872bd9bcec` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 6 / 0 |
| test files | tests/utils/test_agent_card_display.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
