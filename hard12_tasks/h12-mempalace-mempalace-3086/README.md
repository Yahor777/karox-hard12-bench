# HARD12 task `h12-mempalace-mempalace-3086`

| item | value |
|---|---|
| source | https://github.com/MemPalace/mempalace/pull/3086 |
| issue | #3084 (created 2026-11-30) |
| PR created / merged | 2026-11-30 / 2026-12-01 |
| base | `87ae5024d8eef885536258f5cb74cc1de8dcf9fd` |
| image base | `swerebench/sweb.eval.x86_64.mempalace_1776_mempalace-1004:latest` |
| F2P / P2P | 1 / 118 |
| test files | tests/test_sqlite_exact_backend.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
