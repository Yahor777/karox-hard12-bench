# HARD12 task `h12-open-telemetry-opentelemetry-python-4847`

| item | value |
|---|---|
| source | https://github.com/open-telemetry/opentelemetry-python/pull/4847 |
| issue | #4836 (created 2025-12-03) |
| PR created / merged | 2025-12-10 / 2025-12-10 |
| base | `13c8edc4cf779b55a1aa9d9364548f6c479f7ef6` |
| image base | `swerebench/sweb.eval.x86_64.open-telemetry_1776_opentelemetry-python-4891:latest` |
| F2P / P2P | 1 / 40 |
| test files | opentelemetry-sdk/tests/test_configurator.py, tests/opentelemetry-test-utils/src/opentelemetry/test/globals_test.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
