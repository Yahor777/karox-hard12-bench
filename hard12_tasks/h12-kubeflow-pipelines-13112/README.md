# HARD12 task `h12-kubeflow-pipelines-13112`

| item | value |
|---|---|
| source | https://github.com/kubeflow/pipelines/pull/13112 |
| issue | #10722 (created 2024-04-22) |
| PR created / merged | 2026-03-23 / 2026-03-27 |
| base | `98f5b7a300ee52d6c530b429558b718ade9fdb7a` |
| image base | `swerebench/sweb.eval.x86_64.kubeflow_1776_pipelines-13112:latest` |
| F2P / P2P | 7 / 278 |
| test files | sdk/python/kfp/compiler/compiler_test.py, sdk/python/kfp/dsl/pipeline_task_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
