# HARD12 task `h12-pyinfra-dev-pyinfra-1630`

| item | value |
|---|---|
| source | https://github.com/pyinfra-dev/pyinfra/pull/1630 |
| issue | #1592 (created 2026-03-08) |
| PR created / merged | 2026-03-24 / 2026-04-19 |
| base | `e3f41dca4bd5150eb913199c6e512fe0f776eb1f` |
| image base | `swerebench/sweb.eval.x86_64.pyinfra-dev_1776_pyinfra-1679_interface:latest` |
| F2P / P2P | 7 / 4 |
| test files | tests/test_connectors/test_sshuserclient.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
