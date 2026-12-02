# HARD12 task `h12-ag2ai-faststream-3365`

| item | value |
|---|---|
| source | https://github.com/ag2ai/faststream/pull/3365 |
| issue | #3259 (created 2026-10-07) |
| PR created / merged | 2026-11-17 / 2026-11-25 |
| base | `07407bf39da25aeae2944bca2616ae79589e288d` |
| image base | `swerebench/sweb.eval.x86_64.ag2ai_1776_faststream-2701:latest` |
| F2P / P2P | 3 / 1 |
| test files | tests/brokers/confluent/test_producer_delivery.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
