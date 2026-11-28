# HARD12 task `h12-getmoto-moto-9865`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9865 |
| issue | #9832 (created 2026-03-09) |
| PR created / merged | 2026-03-13 / 2026-03-17 |
| base | `b01bd657bce0cf52ef088c994e4d612a2d3cff48` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 2 / 11 |
| test files | tests/test_s3/test_s3_utils.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
