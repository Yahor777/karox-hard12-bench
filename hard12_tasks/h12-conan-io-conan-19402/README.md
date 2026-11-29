# HARD12 task `h12-conan-io-conan-19402`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19402 |
| issue | #19313 (created 2025-11-26) |
| PR created / merged | 2025-12-18 / 2025-12-19 |
| base | `bd7ad6aaa2079c62206517e38fc5c662a0f8e857` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 2 / 32 |
| test files | test/integration/cache/cache2_update_test.py, test/integration/remote/test_local_recipes_index.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
