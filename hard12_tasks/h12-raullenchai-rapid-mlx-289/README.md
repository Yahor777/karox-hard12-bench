# HARD12 task `h12-raullenchai-rapid-mlx-289`

| item | value |
|---|---|
| source | https://github.com/raullenchai/Rapid-MLX/pull/289 |
| issue | #219 (created 2026-05-05) |
| PR created / merged | 2026-05-07 / 2026-05-07 |
| base | `67c49b5bec9a049e361785090a20a17f6085886d` |
| image base | `swerebench/sweb.eval.x86_64.raullenchai_1776_rapid-mlx-341_interface:latest` |
| F2P / P2P | 2 / 122 |
| test files | tests/test_reasoning_parsers.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
