# HARD12 task `h12-crossgl-crosstl-5048`

| item | value |
|---|---|
| source | https://github.com/CrossGL/crosstl/pull/5048 |
| issue | #2501 (created 2026-10-21) |
| PR created / merged | 2026-11-22 / 2026-11-25 |
| base | `5d5ac5f376dd4b54a332cf1eefac26ece91925f5` |
| image base | `swerebench/sweb.eval.x86_64.crossgl_1776_crosstl-257:latest` |
| F2P / P2P | 18 / 0 |
| test files | tests/test_backend/test_metal/test_pointer_member_advances.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
