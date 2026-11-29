# HARD12 task `h12-tox-dev-tox-3792`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/3792 |
| issue | #3310 (created 2024-07-18) |
| PR created / merged | 2026-02-20 / 2026-02-20 |
| base | `ee25113aba97cec5f98b15a83684554eab16b233` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 9 / 59 |
| test files | tests/config/cli/test_cli_env_var.py, tests/config/cli/test_cli_ini.py, tests/session/cmd/test_sequential.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
