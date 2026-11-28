# HARD12 task `h12-pyinfra-dev-pyinfra-1728`

| item | value |
|---|---|
| source | https://github.com/pyinfra-dev/pyinfra/pull/1728 |
| issue | #1639 (created 2026-03-27) |
| PR created / merged | 2026-05-06 / 2026-05-07 |
| base | `a35033ce130106c2c26e67c4aba67778564a596a` |
| image base | `swerebench/sweb.eval.x86_64.pyinfra-dev_1776_pyinfra-1679_interface:latest` |
| F2P / P2P | 1 / 14 |
| test files | tests/test_cli/test_cli.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
