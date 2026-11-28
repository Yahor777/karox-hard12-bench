# HARD12 task `h12-mempalace-mempalace-315`

| item | value |
|---|---|
| source | https://github.com/MemPalace/mempalace/pull/315 |
| issue | #296 (created 2026-04-08) |
| PR created / merged | 2026-04-09 / 2026-04-09 |
| base | `69afba3b288db2fb2a2f7b1a32cc9b49744f7f69` |
| image base | `swerebench/sweb.eval.x86_64.mempalace_1776_mempalace-1004:latest` |
| F2P / P2P | 2 / 38 |
| test files | tests/test_cli.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
