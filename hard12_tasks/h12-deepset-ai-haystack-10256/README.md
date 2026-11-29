# HARD12 task `h12-deepset-ai-haystack-10256`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10256 |
| issue | #9423 (created 2025-05-22) |
| PR created / merged | 2025-12-17 / 2026-01-05 |
| base | `b319ede63bd3502af39dfffdd9f4f30119f4f441` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 5 / 35 |
| test files | test/tools/test_component_tool.py, test/tools/test_pipeline_tool.py, test/tools/test_tool.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
