# HARD12 task `h12-deepset-ai-haystack-10783`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10783 |
| issue | #10720 (created 2026-03-03) |
| PR created / merged | 2026-03-10 / 2026-03-11 |
| base | `3feedd5d90d9fdee90fa555d416950c823f5f329` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 6 / 116 |
| test files | test/core/pipeline/test_pipeline_base.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
