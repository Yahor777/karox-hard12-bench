# HARD12 task `h12-tox-dev-tox-3820`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/3820 |
| issue | #3818 (created 2026-02-24) |
| PR created / merged | 2026-02-24 / 2026-02-24 |
| base | `0aa99e77ef440bbd4cde9db3b4b84eb66bfeb38f` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 1 / 72 |
| test files | tests/tox_env/python/pip/req/test_file.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
