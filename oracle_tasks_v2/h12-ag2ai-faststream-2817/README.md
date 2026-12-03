# HARD12 task `h12-ag2ai-faststream-2817`

| item | value |
|---|---|
| source | https://github.com/ag2ai/faststream/pull/2817 |
| issue | #2816 (created 2026-03-31) |
| PR created / merged | 2026-03-31 / 2026-03-31 |
| base | `a7c32c5a447a394db4a96f73db40d885f6fea044` |
| image base | `swerebench/sweb.eval.x86_64.ag2ai_1776_faststream-2701:latest` |
| F2P / P2P | 1 / 12 |
| test files | tests/cli/utils/test_imports.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
