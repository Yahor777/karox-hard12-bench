# HARD12 task `h12-pdm-project-pdm-4027`

| item | value |
|---|---|
| source | https://github.com/pdm-project/pdm/pull/4027 |
| issue | #4024 (created 2026-11-24) |
| PR created / merged | 2026-11-25 / 2026-11-25 |
| base | `9f9483e974b8f929f5c86503f2544c365939b03b` |
| image base | `swerebench/sweb.eval.x86_64.pdm-project_1776_pdm-3759:latest` |
| F2P / P2P | 3 / 11 |
| test files | tests/environments/test_environment.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
