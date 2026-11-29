# HARD12 task `h12-pasteurlabs-tesseract-core-488`

| item | value |
|---|---|
| source | https://github.com/pasteurlabs/tesseract-core/pull/488 |
| issue | #356 (created 2025-08-28) |
| PR created / merged | 2026-02-24 / 2026-02-26 |
| base | `3cac724be4dc5d01673629b811fdc1b870b4a859` |
| image base | `swerebench/sweb.eval.x86_64.pasteurlabs_1776_tesseract-core-302:latest` |
| F2P / P2P | 1 / 25 |
| test files | tests/runtime_tests/test_runtime_cli.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
