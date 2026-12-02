# HARD12 task `h12-getmoto-moto-9354`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9354 |
| issue | #9262 (created 2025-09-03) |
| PR created / merged | 2025-10-09 / 2025-10-10 |
| base | `cb323501224d2f27a6a0d7140f0dc355d9640bbc` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 13 |
| test files | tests/test_awslambda/__init__.py, tests/test_awslambda/test_lambda_layers.py, tests/test_cloudformation/test_cloudformation_stack_integration.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
