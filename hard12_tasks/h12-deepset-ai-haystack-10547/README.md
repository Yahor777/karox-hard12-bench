# HARD12 task `h12-deepset-ai-haystack-10547`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10547 |
| issue | #10543 (created 2026-02-10) |
| PR created / merged | 2026-02-10 / 2026-02-11 |
| base | `39207720a4f925a76a760d38175086bcb10df061` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 1 / 26 |
| test files | test/core/component/test_component.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
