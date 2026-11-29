# HARD12 task `h12-pasteurlabs-tesseract-core-471`

| item | value |
|---|---|
| source | https://github.com/pasteurlabs/tesseract-core/pull/471 |
| issue | #449 (created 2026-01-15) |
| PR created / merged | 2026-02-11 / 2026-02-19 |
| base | `c9e797a7aaf82d8771094c7437208ea50fe515d9` |
| image base | `swerebench/sweb.eval.x86_64.pasteurlabs_1776_tesseract-core-302:latest` |
| F2P / P2P | 4 / 100 |
| test files | tests/runtime_tests/test_core.py, tests/runtime_tests/test_runtime_cli.py, tests/runtime_tests/test_schema_types.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
