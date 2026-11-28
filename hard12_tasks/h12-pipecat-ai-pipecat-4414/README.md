# HARD12 task `h12-pipecat-ai-pipecat-4414`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/4414 |
| issue | #4264 (created 2026-04-09) |
| PR created / merged | 2026-05-04 / 2026-05-04 |
| base | `b363b91d1282c981b0abd1858efe0c2c797ed752` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 3 / 46 |
| test files | tests/test_context_aggregators_universal.py, tests/test_tts_frame_ordering.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
