# HARD12 task `h12-pipecat-ai-pipecat-5912`

| item | value |
|---|---|
| source | https://github.com/pipecat-ai/pipecat/pull/5912 |
| issue | #5263 (created 2026-08-09) |
| PR created / merged | 2026-09-25 / 2026-11-30 |
| base | `291ad5ed55183dbc194f05a0c45d4499465c71dd` |
| image base | `swerebench/sweb.eval.x86_64.pipecat-ai_1776_pipecat-4283:latest` |
| F2P / P2P | 3 / 14 |
| test files | tests/test_flows_actions.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
