# HARD12 task `h12-getmoto-moto-9641`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9641 |
| issue | #9441 (created 2025-11-04) |
| PR created / merged | 2026-01-11 / 2026-01-12 |
| base | `32b5940bd82cdbbb5d97ee82fba51316ef367dfd` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 6 |
| test files | tests/test_logs/test_integration.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
