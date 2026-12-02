# HARD12 task `h12-python-wheel-build-fromager-775`

| item | value |
|---|---|
| source | https://github.com/python-wheel-build/fromager/pull/775 |
| issue | #655 (created 2025-07-07) |
| PR created / merged | 2025-09-22 / 2025-10-02 |
| base | `ecdc251128d968dd598158ac78d8657a332b7a36` |
| image base | `swerebench/sweb.eval.x86_64.python-wheel-build_1776_fromager-1124:latest` |
| F2P / P2P | 2 / 3 |
| test files | tests/test_pyproject.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
