# HARD12 task `h12-python-wheel-build-fromager-1100`

| item | value |
|---|---|
| source | https://github.com/python-wheel-build/fromager/pull/1100 |
| issue | #1079 (created 2026-04-22) |
| PR created / merged | 2026-04-30 / 2026-05-04 |
| base | `06e6317bbe190afae128884d0f62886fa1a4f435` |
| image base | `swerebench/sweb.eval.x86_64.python-wheel-build_1776_fromager-1124:latest` |
| F2P / P2P | 4 / 47 |
| test files | tests/test_list_overrides.py, tests/test_packagesettings.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
