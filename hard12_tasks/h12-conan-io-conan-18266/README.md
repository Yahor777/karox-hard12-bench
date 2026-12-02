# HARD12 task `h12-conan-io-conan-18266`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/18266 |
| issue | #11042 (created 2022-04-19) |
| PR created / merged | 2025-05-08 / 2025-09-25 |
| base | `7db93e5e2035f551dafcdd9ff1a1ce6a1f66531c` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 2 / 18 |
| test files | test/integration/environment/test_env.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
