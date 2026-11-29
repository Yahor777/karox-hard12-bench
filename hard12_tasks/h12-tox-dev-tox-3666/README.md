# HARD12 task `h12-tox-dev-tox-3666`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/3666 |
| issue | #3561 (created 2025-07-13) |
| PR created / merged | 2026-01-08 / 2026-01-08 |
| base | `8a69efd8addef58643f2c89f13bcecb82d04df51` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 4 / 27 |
| test files | tests/tox_env/python/test_python_runner.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
