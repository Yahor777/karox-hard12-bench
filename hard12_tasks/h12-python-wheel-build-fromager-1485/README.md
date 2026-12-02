# HARD12 task `h12-python-wheel-build-fromager-1485`

| item | value |
|---|---|
| source | https://github.com/python-wheel-build/fromager/pull/1485 |
| issue | #1462 (created 2026-11-09) |
| PR created / merged | 2026-11-24 / 2026-11-24 |
| base | `93023a957e1d7ef1f2f14e746cd5c1c8701849a5` |
| image base | `swerebench/sweb.eval.x86_64.python-wheel-build_1776_fromager-1124:latest` |
| F2P / P2P | 7 / 0 |
| test files | tests/test_request_session.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
