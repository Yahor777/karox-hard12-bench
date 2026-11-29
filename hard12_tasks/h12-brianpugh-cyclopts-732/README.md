# HARD12 task `h12-brianpugh-cyclopts-732`

| item | value |
|---|---|
| source | https://github.com/BrianPugh/cyclopts/pull/732 |
| issue | #731 (created 2026-01-09) |
| PR created / merged | 2026-01-12 / 2026-01-13 |
| base | `dcaf8d9ee3dcef4972ebe4f4dd04cb333105c94c` |
| image base | `swerebench/sweb.eval.x86_64.brianpugh_1776_cyclopts-701:latest` |
| F2P / P2P | 1 / 48 |
| test files | tests/config/test_dict.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
