# HARD12 task `h12-open-telemetry-opentelemetry-python-5120`

| item | value |
|---|---|
| source | https://github.com/open-telemetry/opentelemetry-python/pull/5120 |
| issue | #5054 (created 2026-04-07) |
| PR created / merged | 2026-04-17 / 2026-04-22 |
| base | `8c82502034277e088c902859a6071bea92281b3a` |
| image base | `swerebench/sweb.eval.x86_64.open-telemetry_1776_opentelemetry-python-4891:latest` |
| F2P / P2P | 2 / 37 |
| test files | opentelemetry-sdk/tests/resources/test_resources.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
