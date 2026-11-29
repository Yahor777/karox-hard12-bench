# HARD12 task `h12-getmoto-moto-9585`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9585 |
| issue | #9560 (created 2025-12-16) |
| PR created / merged | 2025-12-23 / 2025-12-25 |
| base | `1fe3d5fea3f8a9fb96cb03ccf0617c7d81c7a187` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 2 / 228 |
| test files | tests/test_dynamodb/exceptions/test_dynamodb_exceptions.py, tests/test_dynamodb/test_dynamodb.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
