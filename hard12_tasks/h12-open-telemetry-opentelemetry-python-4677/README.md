# HARD12 task `h12-open-telemetry-opentelemetry-python-4677`

| item | value |
|---|---|
| source | https://github.com/open-telemetry/opentelemetry-python/pull/4677 |
| issue | #4671 (created 2025-07-09) |
| PR created / merged | 2025-07-10 / 2025-09-11 |
| base | `dd93fa759040b1ac860e9f7131bce44bbb3c0b97` |
| image base | `swerebench/sweb.eval.x86_64.open-telemetry_1776_opentelemetry-python-4891:latest` |
| F2P / P2P | 2 / 19 |
| test files | opentelemetry-sdk/tests/logs/test_handler.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
