# HARD12 task `h12-uxarray-uxarray-1492`

| item | value |
|---|---|
| source | https://github.com/UXARRAY/uxarray/pull/1492 |
| issue | #1490 (created 2026-04-14) |
| PR created / merged | 2026-04-16 / 2026-04-17 |
| base | `edded0c902423910eab432b7e14bcf42ae10dd8e` |
| image base | `swerebench/sweb.eval.x86_64.uxarray_1776_uxarray-1423:latest` |
| F2P / P2P | 8 / 0 |
| test files | test/core/test_dataset.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
