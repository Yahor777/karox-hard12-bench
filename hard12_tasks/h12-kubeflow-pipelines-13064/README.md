# HARD12 task `h12-kubeflow-pipelines-13064`

| item | value |
|---|---|
| source | https://github.com/kubeflow/pipelines/pull/13064 |
| issue | #13061 (created 2026-03-18) |
| PR created / merged | 2026-03-18 / 2026-03-18 |
| base | `4879f5abdd996cab574a07eb402e9df7cf697614` |
| image base | `swerebench/sweb.eval.x86_64.kubeflow_1776_pipelines-13112:latest` |
| F2P / P2P | 3 / 8 |
| test files | sdk/python/kfp/local/executor_input_utils_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
