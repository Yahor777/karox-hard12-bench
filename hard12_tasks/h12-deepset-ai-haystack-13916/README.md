# HARD12 task `h12-deepset-ai-haystack-13916`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/13916 |
| issue | #13915 (created 2026-11-25) |
| PR created / merged | 2026-11-25 / 2026-11-30 |
| base | `bbe4efe50c716d6d05a0637980db3b641236e613` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 5 / 20 |
| test files | test/components/converters/test_pptx_to_document.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
