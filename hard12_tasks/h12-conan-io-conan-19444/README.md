# HARD12 task `h12-conan-io-conan-19444`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19444 |
| issue | #19385 (created 2025-12-14) |
| PR created / merged | 2026-01-08 / 2026-01-26 |
| base | `8b234bb2240e1aa90f2a87552a27f3bcdd873bfa` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 6 / 28 |
| test files | test/functional/toolchains/cmake/cmakedeps2/test_cmakeconfigdeps_new.py, test/integration/toolchains/cmake/cmakedeps2/test_cmakedeps.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
