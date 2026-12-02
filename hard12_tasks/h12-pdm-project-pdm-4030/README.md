# HARD12 task `h12-pdm-project-pdm-4030`

| item | value |
|---|---|
| source | https://github.com/pdm-project/pdm/pull/4030 |
| issue | #4029 (created 2026-11-25) |
| PR created / merged | 2026-11-25 / 2026-11-30 |
| base | `4d5c6216fe96c6cb476d1e993a852d6760f7e1ae` |
| image base | `swerebench/sweb.eval.x86_64.pdm-project_1776_pdm-3759:latest` |
| F2P / P2P | 10 / 177 |
| test files | tests/test_formats.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
