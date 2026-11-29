# HARD12 task `h12-pipecat-ai-pipecat-3499`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/3499 |
| issue | #3116 (created 2025-11-21) |
| PR created / merged | 2026-01-19 / 2026-01-20 |
| base | `5fc46cc45068fe002caba0396685e794399b149a` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 1 / 1 |
| test files | tests/test_livekit_transport.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
