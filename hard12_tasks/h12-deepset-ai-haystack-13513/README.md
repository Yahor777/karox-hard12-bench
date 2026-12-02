# HARD12 task `h12-deepset-ai-haystack-13513`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/13513 |
| issue | #13512 (created 2026-10-31) |
| PR created / merged | 2026-10-31 / 2026-11-24 |
| base | `8e38c633190ee43b80c136b335f8c9d6c79cc5d6` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 9 / 8 |
| test files | test/components/preprocessors/test_document_preprocessor.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
