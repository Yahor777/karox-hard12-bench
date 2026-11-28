# HARD12 task `h12-pypsa-pypsa-1609`

| item | value |
|---|---|
| source | https://github.com/PyPSA/PyPSA/pull/1609 |
| issue | #1607 (created 2026-03-06) |
| PR created / merged | 2026-03-09 / 2026-03-10 |
| base | `19f7360da8ba079b645d5f1fa6491f50606bf9af` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_pypsa-1653:latest` |
| F2P / P2P | 4 / 31 |
| test files | test/test_consistency_check.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
