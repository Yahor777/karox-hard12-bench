# HARD12 task `h12-pypsa-linopy-1202`

| item | value |
|---|---|
| source | https://github.com/PyPSA/linopy/pull/1202 |
| issue | #1178 (created 2026-11-18) |
| PR created / merged | 2026-11-23 / 2026-11-24 |
| base | `2529a968265dff8e68fbc0f611a448354f88c6ee` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_linopy-494:latest` |
| F2P / P2P | 7 / 38 |
| test files | test/test_constraints.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
