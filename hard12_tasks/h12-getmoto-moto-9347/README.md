# HARD12 task `h12-getmoto-moto-9347`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9347 |
| issue | #9050 (created 2025-07-07) |
| PR created / merged | 2025-10-07 / 2025-10-07 |
| base | `1be15764fa0387398219926d2271e49c8ee96274` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 6 / 30 |
| test files | tests/test_ec2/__init__.py, tests/test_ec2/test_transit_gateway.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
