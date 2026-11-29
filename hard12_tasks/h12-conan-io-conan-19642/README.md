# HARD12 task `h12-conan-io-conan-19642`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19642 |
| issue | #19638 (created 2026-02-19) |
| PR created / merged | 2026-02-19 / 2026-02-20 |
| base | `7d5be33cc42eee95fcc5bd167175c606d3a6f0a7` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 8 / 69 |
| test files | test/integration/toolchains/cmake/test_cmaketoolchain.py, test/unittests/tools/cmake/test_cmake_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
