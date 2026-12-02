# HARD12 task `h12-open-telemetry-opentelemetry-python-4934`

| item | value |
|---|---|
| source | https://github.com/open-telemetry/opentelemetry-python/pull/4934 |
| issue | #4928 (created 2026-02-20) |
| PR created / merged | 2026-02-24 / 2026-03-13 |
| base | `28b6852f765c79bd621d1cb1918a98e3a833e02e` |
| image base | `swerebench/sweb.eval.x86_64.open-telemetry_1776_opentelemetry-python-4891:latest` |
| F2P / P2P | 4 / 119 |
| test files | opentelemetry-api/tests/attributes/test_attributes.py, opentelemetry-sdk/tests/test_util.py, opentelemetry-sdk/tests/trace/test_trace.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
