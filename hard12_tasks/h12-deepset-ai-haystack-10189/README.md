# HARD12 task `h12-deepset-ai-haystack-10189`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10189 |
| issue | #10127 (created 2025-11-24) |
| PR created / merged | 2025-12-03 / 2025-12-10 |
| base | `e4ca3ef14971cee951900c5ab80610a8e7e1eec6` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 2 / 27 |
| test files | test/components/routers/test_conditional_router.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
