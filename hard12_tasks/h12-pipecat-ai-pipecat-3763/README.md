# HARD12 task `h12-pipecat-ai-pipecat-3763`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/3763 |
| issue | #3698 (created 2026-02-10) |
| PR created / merged | 2026-02-17 / 2026-02-19 |
| base | `3537420d91f81c5bd7e033b9d60efe322e5e18d9` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 1 / 4 |
| test files | tests/test_openai_llm_timeout.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
