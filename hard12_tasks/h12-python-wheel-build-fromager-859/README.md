# HARD12 task `h12-python-wheel-build-fromager-859`

| item | value |
|---|---|
| source | https://github.com/python-wheel-build/fromager/pull/859 |
| issue | #858 (created 2025-11-18) |
| PR created / merged | 2025-11-19 / 2025-12-03 |
| base | `81d7024ed6cadb9039bb58c77d5d40bc9c3747f5` |
| image base | `swerebench/sweb.eval.x86_64.python-wheel-build_1776_fromager-1124:latest` |
| F2P / P2P | 2 / 24 |
| test files | tests/test_resolver.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
