# HARD12 task `h12-conan-io-conan-19858`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19858 |
| issue | #19854 (created 2026-04-10) |
| PR created / merged | 2026-04-10 / 2026-04-13 |
| base | `e2d076a2c86d831aeffc0d5f01913e4a597b4ad9` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 4 / 162 |
| test files | test/integration/tools/system/package_manager_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
