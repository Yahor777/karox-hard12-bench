# HARD12 task `h12-brianpugh-cyclopts-693`

| item | value |
|---|---|
| source | https://github.com/BrianPugh/cyclopts/pull/693 |
| issue | #691 (created 2025-11-14) |
| PR created / merged | 2025-11-14 / 2025-11-14 |
| base | `00381490ed9fafb0c7eea912d9412992319c49c6` |
| image base | `swerebench/sweb.eval.x86_64.brianpugh_1776_cyclopts-701:latest` |
| F2P / P2P | 5 / 52 |
| test files | tests/test_bind_attrs.py, tests/test_bind_dataclasses.py, tests/test_pydantic.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
