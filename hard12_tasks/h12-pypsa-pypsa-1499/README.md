# HARD12 task `h12-pypsa-pypsa-1499`

| item | value |
|---|---|
| source | https://github.com/PyPSA/PyPSA/pull/1499 |
| issue | #1496 (created 2025-12-16) |
| PR created / merged | 2025-12-19 / 2025-12-22 |
| base | `4cdf3132faa3d3f0fbaecb813868c554fe98c951` |
| image base | `swerebench/sweb.eval.x86_64.pypsa_1776_pypsa-1653:latest` |
| F2P / P2P | 5 / 10 |
| test files | test/test_consistency_check.py, test/test_stochastic.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
