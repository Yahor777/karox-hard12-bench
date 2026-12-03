# HARD12 task `h12-brianpugh-cyclopts-728`

| item | value |
|---|---|
| source | https://github.com/BrianPugh/cyclopts/pull/728 |
| issue | #725 (created 2026-01-04) |
| PR created / merged | 2026-01-05 / 2026-01-05 |
| base | `7002a1b9f1a69d25899ec0d45259242627bacd25` |
| image base | `swerebench/sweb.eval.x86_64.brianpugh_1776_cyclopts-701:latest` |
| F2P / P2P | 1 / 25 |
| test files | tests/test_pydantic.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
