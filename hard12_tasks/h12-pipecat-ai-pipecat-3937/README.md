# HARD12 task `h12-pipecat-ai-pipecat-3937`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/3937 |
| issue | #3832 (created 2026-02-25) |
| PR created / merged | 2026-03-06 / 2026-03-09 |
| base | `3199168d3ec65f9ee93e4e09cb284bac8f39a99b` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 4 / 42 |
| test files | tests/test_context_summarization.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
