# HARD12 task `h12-ag2ai-faststream-3375`

| item | value |
|---|---|
| source | https://github.com/ag2ai/faststream/pull/3375 |
| issue | #3364 (created 2026-11-16) |
| PR created / merged | 2026-11-20 / 2026-12-01 |
| base | `d78fc4298629666fa4171bb37feeb5397445afd4` |
| image base | `swerebench/sweb.eval.x86_64.ag2ai_1776_faststream-2701:latest` |
| F2P / P2P | 6 / 19 |
| test files | tests/application/test_app_provider.py, tests/asgi/test_app.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
