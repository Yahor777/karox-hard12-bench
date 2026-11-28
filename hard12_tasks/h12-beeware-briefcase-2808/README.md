# HARD12 task `h12-beeware-briefcase-2808`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2808 |
| issue | #2782 (created 2026-03-31) |
| PR created / merged | 2026-04-24 / 2026-04-26 |
| base | `12dcaefc6982fa3a52f1dc70efdc7e963db7f60b` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 3 / 33 |
| test files | tests/platforms/windows/app/create/test_create.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
