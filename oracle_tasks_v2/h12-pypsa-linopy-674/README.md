# HARD12 task `h12-pypsa-linopy-674`

| item | value |
|---|---|
| source | https://github.com/PyPSA/linopy/pull/674 |
| issue | #525 (created 2025-11-26) |
| PR created / merged | 2026-05-07 / 2026-05-07 |
| base | `4ce1289ac271c917b689430348e54d601cd02a2c` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_linopy-494:latest` |
| F2P / P2P | 1 / 24 |
| test files | test/test_io.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
