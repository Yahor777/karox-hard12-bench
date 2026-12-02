# HARD12 task `h12-idaholab-montepy-822`

| item | value |
|---|---|
| source | https://github.com/idaholab/MontePy/pull/822 |
| issue | #808 (created 2025-09-12) |
| PR created / merged | 2025-10-09 / 2025-10-09 |
| base | `102c5705074be8d71331c60e0211c6770f6806b8` |
| image base | `swerebench/sweb.eval.x86_64.idaholab_1776_montepy-933_interface:latest` |
| F2P / P2P | 5 / 35 |
| test files | tests/test_universe.py, tests/test_universe_integration.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
