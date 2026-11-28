# HARD12 task `h12-mempalace-mempalace-1177`

| item | value |
|---|---|
| source | https://github.com/MemPalace/mempalace/pull/1177 |
| issue | #1090 (created 2026-04-21) |
| PR created / merged | 2026-04-24 / 2026-04-26 |
| base | `0d9929c0dd31f5f8368d55300c2e71d8eb0f4e46` |
| image base | `swerebench/sweb.eval.x86_64.mempalace_1776_mempalace-1004:latest` |
| F2P / P2P | 3 / 32 |
| test files | tests/test_backends.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
