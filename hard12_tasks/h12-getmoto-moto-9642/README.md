# HARD12 task `h12-getmoto-moto-9642`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9642 |
| issue | #9637 (created 2026-01-09) |
| PR created / merged | 2026-01-13 / 2026-01-13 |
| base | `8e9e14aafae022a1a7b7c449e689cc9443f0fb11` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 110 |
| test files | tests/test_sns/test_publishing.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
