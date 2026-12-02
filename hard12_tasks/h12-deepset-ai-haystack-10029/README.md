# HARD12 task `h12-deepset-ai-haystack-10029`

| item | value |
|---|---|
| source | https://github.com/deepset-ai/haystack/pull/10029 |
| issue | #10026 (created 2025-11-06) |
| PR created / merged | 2025-11-06 / 2025-11-06 |
| base | `b88493ac79e1b5e073922ca63e2eb31252041f0a` |
| image base | `swerebench/sweb.eval.x86_64.deepset-ai_1776_haystack-10547:latest` |
| F2P / P2P | 1 / 1 |
| test files | test/core/pipeline/test_pipeline_crash_agent_pipeline_snapshot_raised.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
