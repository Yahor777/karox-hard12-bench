# HARD12 task `h12-ag2ai-faststream-2701`

| item | value |
|---|---|
| source | https://github.com/ag2ai/faststream/pull/2701 |
| issue | #2699 (created 2025-12-02) |
| PR created / merged | 2025-12-02 / 2025-12-02 |
| base | `6ac6f967e847212803c119f3092a121ac7d9afef` |
| image base | `swerebench/sweb.eval.x86_64.ag2ai_1776_faststream-2701:latest` |
| F2P / P2P | 1 / 3 |
| test files | tests/application/test_delayed_broker.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
