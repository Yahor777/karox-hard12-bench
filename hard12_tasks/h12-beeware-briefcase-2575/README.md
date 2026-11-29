# HARD12 task `h12-beeware-briefcase-2575`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2575 |
| issue | #2574 (created 2025-11-21) |
| PR created / merged | 2025-11-22 / 2025-11-28 |
| base | `db1c588e6879c0e23401dfbdbfb35fd25ce1c6f0` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 2 / 35 |
| test files | tests/commands/dev/test_call.py, tests/commands/run/test_call.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
