# HARD12 task `h12-deepset-ai-haystack-9754`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/9754 |
| issue | #8276 (created 2024-08-23) |
| PR created / merged | 2025-09-02 / 2025-09-16 |
| base | `e3d4e9e9450b30ab236c04aa42183c6e7e91a576` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 4 / 31 |
| test files | test/components/generators/chat/test_azure.py, test/components/generators/chat/test_openai.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
