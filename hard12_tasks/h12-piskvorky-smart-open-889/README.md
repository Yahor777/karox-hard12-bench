# HARD12 task `h12-piskvorky-smart-open-889`

| item | value |
|---|---|
| source | https://github.com/piskvorky/smart_open/pull/889 |
| issue | #667 (created 2021-11-09) |
| PR created / merged | 2025-10-11 / 2025-10-11 |
| base | `14acc8c576311660addf6eae306517653ca9743f` |
| image base | `swerebench/sweb.eval.x86_64.piskvorky_1776_smart_open-892:latest` |
| F2P / P2P | 1 / 75 |
| test files | tests/test_s3.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
