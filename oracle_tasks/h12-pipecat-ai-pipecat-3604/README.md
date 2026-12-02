# HARD12 task `h12-pipecat-ai-pipecat-3604`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/3604 |
| issue | #3603 (created 2026-01-30) |
| PR created / merged | 2026-01-31 / 2026-01-31 |
| base | `342ae7af41ff2e7316ef3d2fbb80fa4c3011ff3a` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 1 / 7 |
| test files | tests/test_ivr_navigation.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
