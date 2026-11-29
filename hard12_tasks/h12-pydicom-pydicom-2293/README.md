# HARD12 task `h12-pydicom-pydicom-2293`

| item | value |
|---|---|
| source | https://github.com/pydicom/pydicom/pull/2293 |
| issue | #2290 (created 2026-02-03) |
| PR created / merged | 2026-02-08 / 2026-02-08 |
| base | `efebd34842b06b6b0ee6838949fbdb2ac0044d69` |
| image base | `swerebench/sweb.eval.x86_64.pydicom_1776_pydicom-2251:latest` |
| F2P / P2P | 1 / 17 |
| test files | tests/test_rawread.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
