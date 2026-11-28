# HARD12 task `h12-python-wheel-build-fromager-1029`

| item | value |
|---|---|
| source | https://github.com/python-wheel-build/fromager/pull/1029 |
| issue | #1025 (created 2026-04-06) |
| PR created / merged | 2026-04-06 / 2026-04-17 |
| base | `1109dac622eab43f41f3d91ca6462badccc11003` |
| image base | `swerebench/sweb.eval.x86_64.python-wheel-build_1776_fromager-1124:latest` |
| F2P / P2P | 6 / 15 |
| test files | tests/test_bootstrapper.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
