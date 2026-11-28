# HARD12 task `h12-ag2ai-faststream-2855`

| item | value |
|---|---|
| source | https://github.com/ag2ai/faststream/pull/2855 |
| issue | #2611 (created 2025-10-23) |
| PR created / merged | 2026-05-04 / 2026-05-04 |
| base | `150066ec33f58054cdbc48d6ac1930fb9c35d838` |
| image base | `swerebench/sweb.eval.x86_64.ag2ai_1776_faststream-2701:latest` |
| F2P / P2P | 3 / 0 |
| test files | tests/brokers/redis/test_consume.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
