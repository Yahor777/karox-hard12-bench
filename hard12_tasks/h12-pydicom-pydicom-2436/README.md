# HARD12 task `h12-pydicom-pydicom-2436`

| item | value |
|---|---|
| source | https://github.com/pydicom/pydicom/pull/2436 |
| issue | #2435 (created 2026-11-24) |
| PR created / merged | 2026-11-24 / 2026-11-24 |
| base | `1ae0656114959d072cf9f4abe990db973e397355` |
| image base | `swerebench/sweb.eval.x86_64.pydicom_1776_pydicom-2251:latest` |
| F2P / P2P | 1 / 41 |
| test files | tests/test_json.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
