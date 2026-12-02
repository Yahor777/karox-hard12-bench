# HARD12 task `h12-conan-io-conan-19078`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19078 |
| issue | #19059 (created 2025-10-09) |
| PR created / merged | 2025-10-13 / 2025-10-20 |
| base | `a4926c5acf405f45ee735724bcaf1cdb1701e8ec` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 1 / 17 |
| test files | test/integration/command/custom_commands_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
