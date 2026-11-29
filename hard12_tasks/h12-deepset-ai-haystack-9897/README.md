# HARD12 task `h12-deepset-ai-haystack-9897`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/9897 |
| issue | #9896 (created 2025-10-19) |
| PR created / merged | 2025-10-19 / 2025-12-03 |
| base | `dfd678eff486287212c521f918c84941e0e713bf` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 15 / 23 |
| test files | test/components/generators/chat/test_openai_responses.py, test/components/retrievers/test_auto_merging_retriever_async.py, test/components/retrievers/test_filter_retriever_async.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
