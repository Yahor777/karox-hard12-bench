# HARD12 task `h12-getmoto-moto-9549`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9549 |
| issue | #9528 (created 2025-12-04) |
| PR created / merged | 2025-12-14 / 2025-12-18 |
| base | `7162cdc6845bbfaece5e9007b4d1e850bfa6fe6a` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 54 |
| test files | tests/test_route53/test_route53.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
