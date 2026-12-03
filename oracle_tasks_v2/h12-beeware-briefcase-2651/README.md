# HARD12 task `h12-beeware-briefcase-2651`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2651 |
| issue | #2635 (created 2026-01-19) |
| PR created / merged | 2026-01-27 / 2026-01-28 |
| base | `cf4f10d5b197aa61ff598b756704ead7cebe6513` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 2 / 4 |
| test files | tests/commands/open/test_call.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
