# HARD12 task `h12-piskvorky-smart-open-887`

| item | value |
|---|---|
| source | https://github.com/piskvorky/smart_open/pull/887 |
| issue | #725 (created 2022-09-21) |
| PR created / merged | 2025-10-09 / 2025-10-20 |
| base | `4b07d25b87390d13a40c3e0560f72e752b5988fd` |
| image base | `swerebench/sweb.eval.x86_64.piskvorky_1776_smart_open-892:latest` |
| F2P / P2P | 5 / 78 |
| test files | tests/test_s3.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
