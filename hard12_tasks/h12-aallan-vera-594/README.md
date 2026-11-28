# HARD12 task `h12-aallan-vera-594`

| item | value |
|---|---|
| source | https://github.com/aallan/vera/pull/594 |
| issue | #588 (created 2026-05-06) |
| PR created / merged | 2026-05-07 / 2026-05-07 |
| base | `ca169255fec26df22d55a2dff2c6170d881609c1` |
| image base | `swerebench/sweb.eval.x86_64.aallan_1776_vera-662_interface:latest` |
| F2P / P2P | 2 / 60 |
| test files | tests/test_runtime_traps.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
