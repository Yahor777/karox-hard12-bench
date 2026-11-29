# HARD12 task `h12-kubeflow-pipelines-12866`

| item | value |
|---|---|
| source | https://github.com/kubeflow/pipelines/pull/12866 |
| issue | #12865 (created 2026-02-20) |
| PR created / merged | 2026-02-20 / 2026-02-23 |
| base | `a7c03ba385193970af68dad4522dafd45913f746` |
| image base | `swerebench/sweb.eval.x86_64.kubeflow_1776_pipelines-13112:latest` |
| F2P / P2P | 8 / 39 |
| test files | sdk/python/kfp/dsl/pipeline_task_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
