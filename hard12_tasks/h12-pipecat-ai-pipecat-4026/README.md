# HARD12 task `h12-pipecat-ai-pipecat-4026`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/4026 |
| issue | #4019 (created 2026-03-13) |
| PR created / merged | 2026-03-13 / 2026-03-17 |
| base | `30d95e3b845bc26de3fadef7e4616359903f6907` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 11 / 0 |
| test files | tests/test_deepgram_stt.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
