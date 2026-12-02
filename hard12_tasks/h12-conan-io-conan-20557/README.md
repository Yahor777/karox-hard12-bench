# HARD12 task `h12-conan-io-conan-20557`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/20557 |
| issue | #20551 (created 2026-11-25) |
| PR created / merged | 2026-11-26 / 2026-11-30 |
| base | `2bd83e595c99d06cf873fcbbf5ec7f7d03995b18` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 7 / 15 |
| test files | test/unittests/model/test_lockfile.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
