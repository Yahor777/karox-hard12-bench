# HARD12 task `h12-conan-io-conan-19539`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19539 |
| issue | #19536 (created 2026-01-30) |
| PR created / merged | 2026-01-30 / 2026-02-05 |
| base | `8f4c35480f7e500abfbba6a8fb5341d73aeda5b1` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 1 / 6 |
| test files | test/functional/toolchains/cmake/test_cps.py, test/integration/cps/test_cps.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
