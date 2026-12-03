# HARD12 task `h12-conan-io-conan-19324`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/19324 |
| issue | #19322 (created 2025-11-27) |
| PR created / merged | 2025-11-27 / 2025-11-27 |
| base | `2830cb565eb2cbfd9e37db4d86a8e4acf5965b9a` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 3 / 74 |
| test files | test/integration/graph/test_replace_requires.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
