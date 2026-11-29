# HARD12 task `h12-pypsa-linopy-544`

| item | value |
|---|---|
| source | https://github.com/PyPSA/linopy/pull/544 |
| issue | #541 (created 2025-12-28) |
| PR created / merged | 2026-01-03 / 2026-01-19 |
| base | `a7efe18fd48ab76ddae12854db9bab655cb341fd` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_linopy-494:latest` |
| F2P / P2P | 5 / 0 |
| test files | test/test_io.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
