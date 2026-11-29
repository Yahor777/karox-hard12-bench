# HARD12 task `h12-idaholab-montepy-830`

| item | value |
|---|---|
| source | https://github.com/idaholab/MontePy/pull/830 |
| issue | #735 (created 2025-04-05) |
| PR created / merged | 2025-10-13 / 2025-11-16 |
| base | `8a0e7afef2e7029209844ff627b5e5a3a88bab8a` |
| image base | `swerebench/sweb.eval.x86_64.idaholab_1776_montepy-933_interface:latest` |
| F2P / P2P | 5 / 114 |
| test files | tests/test_importance.py, tests/test_integration.py, tests/test_universe_integration.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
