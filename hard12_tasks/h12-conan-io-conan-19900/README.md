# HARD12 task `h12-conan-io-conan-19900`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19900 |
| issue | #19899 (created 2026-04-22) |
| PR created / merged | 2026-04-22 / 2026-04-23 |
| base | `0762fe2bdce377fd05633cd67260368550fc9c5a` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 11 / 28 |
| test files | test/functional/command/test_config_install_pkg.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
