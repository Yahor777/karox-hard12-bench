# HARD12 task `h12-deepset-ai-haystack-10152`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10152 |
| issue | #10105 (created 2025-11-20) |
| PR created / merged | 2025-11-27 / 2025-12-02 |
| base | `462a2d4a51547877e49f3df941eb684d701382e3` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 2 / 21 |
| test files | test/components/extractors/test_regex_text_extractor.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
