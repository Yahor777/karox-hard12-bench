# HARD12 task `h12-getmoto-moto-9974`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9974 |
| issue | #9920 (created 2026-03-28) |
| PR created / merged | 2026-04-13 / 2026-04-13 |
| base | `ce70a6031a1a0004e779997bf3aa1454a625ef27` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 96 |
| test files | tests/test_eks/test_eks.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
