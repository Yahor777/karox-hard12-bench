# HARD12 task `h12-open-telemetry-opentelemetry-python-5011`

| item | value |
|---|---|
| source | https://github.com/open-telemetry/opentelemetry-python/pull/5011 |
| issue | #4984 (created 2026-03-16) |
| PR created / merged | 2026-03-25 / 2026-03-27 |
| base | `3f3ffdb3166f5efe2288168dd14fa61174d30557` |
| image base | `swerebench/sweb.eval.x86_64.open-telemetry_1776_opentelemetry-python-4891:latest` |
| F2P / P2P | 7 / 42 |
| test files | opentelemetry-sdk/tests/logs/test_export.py, opentelemetry-sdk/tests/logs/test_handler.py, opentelemetry-sdk/tests/logs/test_multi_log_processor.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
