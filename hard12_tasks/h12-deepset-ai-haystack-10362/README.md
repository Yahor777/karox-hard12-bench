# HARD12 task `h12-deepset-ai-haystack-10362`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10362 |
| issue | #10342 (created 2026-01-12) |
| PR created / merged | 2026-01-13 / 2026-01-13 |
| base | `3b739541b13ac1c75038ff781caf68f65c89be42` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 2 / 39 |
| test files | test/tools/test_component_tool.py, test/tools/test_from_function.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
