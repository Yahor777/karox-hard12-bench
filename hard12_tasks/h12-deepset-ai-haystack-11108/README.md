# HARD12 task `h12-deepset-ai-haystack-11108`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/11108 |
| issue | #10642 (created 2026-02-20) |
| PR created / merged | 2026-04-15 / 2026-04-16 |
| base | `3275154513695b71946cd7ac57256c1b879e9600` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 3 / 28 |
| test files | test/core/pipeline/test_breakpoint.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
