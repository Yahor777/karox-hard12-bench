# HARD12 task `h12-python-wheel-build-fromager-875`

| item | value |
|---|---|
| source | https://github.com/python-wheel-build/fromager/pull/875 |
| issue | #874 (created 2025-12-03) |
| PR created / merged | 2025-12-03 / 2025-12-05 |
| base | `a8d19ce9674aea8fd291f604fd78e7ced63fa49c` |
| image base | `swerebench/sweb.eval.x86_64.python-wheel-build_1776_fromager-1124:latest` |
| F2P / P2P | 3 / 7 |
| test files | tests/test_lint_requirements.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
