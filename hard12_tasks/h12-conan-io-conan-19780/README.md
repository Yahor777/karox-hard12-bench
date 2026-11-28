# HARD12 task `h12-conan-io-conan-19780`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19780 |
| issue | #17474 (created 2024-12-16) |
| PR created / merged | 2026-03-23 / 2026-03-25 |
| base | `034e3a0f8ad12dbf401f31b7845abb44f1c9c5c7` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 1 / 9 |
| test files | test/integration/build_requires/profile_build_requires_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
