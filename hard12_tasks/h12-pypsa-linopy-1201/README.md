# HARD12 task `h12-pypsa-linopy-1201`

| item | value |
|---|---|
| source | https://github.com/PyPSA/linopy/pull/1201 |
| issue | #1182 (created 2026-11-18) |
| PR created / merged | 2026-11-23 / 2026-11-24 |
| base | `8f0806de8797ea12c82584daa463186e4ee626bf` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_linopy-494:latest` |
| F2P / P2P | 6 / 112 |
| test files | test/test_io.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
