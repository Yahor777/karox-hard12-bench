# HARD12 task `h12-kubeflow-pipelines-12414`

| item | value |
|---|---|
| source | https://github.com/kubeflow/pipelines/pull/12414 |
| issue | #12413 (created 2025-11-06) |
| PR created / merged | 2025-11-06 / 2025-12-01 |
| base | `ab7e60779bad1b8419690c9c1ee792355b4669a1` |
| image base | `swerebench/sweb.eval.x86_64.kubeflow_1776_pipelines-13112:latest` |
| F2P / P2P | 1 / 229 |
| test files | sdk/python/kfp/compiler/compiler_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
