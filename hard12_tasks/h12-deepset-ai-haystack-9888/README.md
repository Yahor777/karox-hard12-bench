# HARD12 task `h12-deepset-ai-haystack-9888`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/9888 |
| issue | #9828 (created 2025-09-25) |
| PR created / merged | 2025-10-16 / 2025-10-17 |
| base | `dc1d72228adeaac8e657d3a4946c3e246d45784d` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 3 / 0 |
| test files | test/core/pipeline/test_pipeline_crash_agent_pipeline_snapshot_raised.py, test/core/pipeline/test_pipeline_crash_regular_pipeline_snapshot_is_raised.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
