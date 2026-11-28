# HARD12 task `h12-tox-dev-tox-3899`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/3899 |
| issue | #3894 (created 2026-03-24) |
| PR created / merged | 2026-03-25 / 2026-03-27 |
| base | `16df4d8d54d75b673482ab6021e5aaa3b2d0152a` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 7 / 124 |
| test files | tests/tox_env/python/test_python_api.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
