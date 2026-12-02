# HARD12 task `h12-agentscope-ai-qwenpaw-8100`

| item | value |
|---|---|
| source | https://github.com/agentscope-ai/QwenPaw/pull/8100 |
| issue | #8093 (created 2026-10-03) |
| PR created / merged | 2026-10-03 / 2026-11-26 |
| base | `f83677c7af3eadb6e83309b755e494e2eb54f405` |
| image base | `swerebench/sweb.eval.x86_64.agentscope-ai_1776_qwenpaw-3278:latest` |
| F2P / P2P | 1 / 39 |
| test files | tests/unit/agents/tools/test_view_media.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
