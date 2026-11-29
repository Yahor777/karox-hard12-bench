# HARD12 task `h12-conan-io-conan-19584`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19584 |
| issue | #19583 (created 2026-02-06) |
| PR created / merged | 2026-02-06 / 2026-02-13 |
| base | `c58551643f2bd884441edc8d57336fbb44b5995f` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 2 / 7 |
| test files | test/functional/toolchains/cmake/test_cps.py, test/integration/cps/test_cps.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
