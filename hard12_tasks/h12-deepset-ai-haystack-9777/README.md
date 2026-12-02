# HARD12 task `h12-deepset-ai-haystack-9777`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/9777 |
| issue | #9728 (created 2025-08-20) |
| PR created / merged | 2025-09-09 / 2025-09-15 |
| base | `443101ee78d855821f201e71a82fd6ac8b8c986e` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 8 / 14 |
| test files | test/dataclasses/test_streaming_chunk.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
