# HARD12 task `h12-pipecat-ai-pipecat-4301`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/4301 |
| issue | #4300 (created 2026-04-14) |
| PR created / merged | 2026-04-14 / 2026-04-27 |
| base | `958d90819ff203de0a5ffe5966066c3e0cc2fe7e` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 3 / 0 |
| test files | tests/test_llm_service.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
