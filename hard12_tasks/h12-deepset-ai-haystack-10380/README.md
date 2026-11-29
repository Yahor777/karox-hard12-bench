# HARD12 task `h12-deepset-ai-haystack-10380`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10380 |
| issue | #10305 (created 2026-01-07) |
| PR created / merged | 2026-01-14 / 2026-01-14 |
| base | `66f6290dfb20a08bdb6481b8c49bf7a8a8f25adf` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 3 / 22 |
| test files | test/components/extractors/test_regex_text_extractor.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
