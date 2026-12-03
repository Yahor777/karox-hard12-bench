# HARD12 task `h12-pyinfra-dev-pyinfra-1574`

| item | value |
|---|---|
| source | https://github.com/pyinfra-dev/pyinfra/pull/1574 |
| issue | #1568 (created 2026-02-28) |
| PR created / merged | 2026-03-02 / 2026-03-17 |
| base | `b3e81ca30b3e008ef541110b3debb5e30d7aca53` |
| image base | `swerebench/sweb.eval.x86_64.pyinfra-dev_1776_pyinfra-1679_interface:latest` |
| F2P / P2P | 1 / 8 |
| test files | tests/test_connectors/test_sshuserclient.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
