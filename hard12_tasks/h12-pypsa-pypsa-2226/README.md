# HARD12 task `h12-pypsa-pypsa-2226`

| item | value |
|---|---|
| source | https://github.com/PyPSA/PyPSA/pull/2226 |
| issue | #2114 (created 2026-11-09) |
| PR created / merged | 2026-11-30 / 2026-11-30 |
| base | `345091197e7783f1987f6aa8e80ff0dcd726640c` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_pypsa-1653:latest` |
| F2P / P2P | 3 / 59 |
| test files | test/test_lopf_unit_commitment.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
