# HARD12 task `h12-pydicom-pydicom-2295`

| item | value |
|---|---|
| source | https://github.com/pydicom/pydicom/pull/2295 |
| issue | #2294 (created 2026-02-10) |
| PR created / merged | 2026-02-10 / 2026-02-12 |
| base | `995ea134e32694c26a458675cdde0aad9108ffce` |
| image base | `swerebench/sweb.eval.x86_64.pydicom_1776_pydicom-2251:latest` |
| F2P / P2P | 1 / 191 |
| test files | tests/test_dataset.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
