# HARD12 task `h12-getmoto-moto-10611`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/10611 |
| issue | #10605 (created 2026-11-24) |
| PR created / merged | 2026-11-26 / 2026-11-27 |
| base | `e3e6daf278c0f88b3f5e67851410e8acbdaaf260` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 156 |
| test files | tests/test_s3/test_s3.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
