# HARD12 task `h12-idaholab-montepy-929`

| item | value |
|---|---|
| source | https://github.com/idaholab/MontePy/pull/929 |
| issue | #522 (created 2024-08-28) |
| PR created / merged | 2026-03-14 / 2026-03-20 |
| base | `b188931ef9cf3a0ecbfa091ee537d5541d362524` |
| image base | `swerebench/sweb.eval.x86_64.idaholab_1776_montepy-933_interface:latest` |
| F2P / P2P | 1 / 41 |
| test files | tests/test_surfaces.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
