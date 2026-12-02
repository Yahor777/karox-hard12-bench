# HARD12 task `h12-conan-io-conan-20490`

| item | value |
|---|---|
| source | https://github.com/conan-io/conan/pull/20490 |
| issue | #20489 (created 2026-11-11) |
| PR created / merged | 2026-11-11 / 2026-11-30 |
| base | `8865bb52ab4d612c56e8ff5b6bfcfebb4ba5f813` |
| image base | `swerebench/sweb.eval.x86_64.conan-io_1776_conan-19750:latest` |
| F2P / P2P | 8 / 45 |
| test files | test/integration/sbom/test_cyclonedx.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
