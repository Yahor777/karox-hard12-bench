# HARD12 task `h12-conan-io-conan-18992`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/18992 |
| issue | #18762 (created 2025-08-12) |
| PR created / merged | 2025-09-25 / 2025-09-26 |
| base | `abfe10765dc4c811a89bf9488f5b9f8b9680e741` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 2 / 3 |
| test files | test/functional/toolchains/autotools/test_universal_binaries.py, test/functional/toolchains/gnu/test_universal_binaries.py, test/integration/toolchains/test_raise_on_universal_binaries.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
