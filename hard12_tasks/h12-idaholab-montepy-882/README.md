# HARD12 task `h12-idaholab-montepy-882`

| item | value |
|---|---|
| source | https://github.com/idaholab/MontePy/pull/882 |
| issue | #879 (created 2026-01-14) |
| PR created / merged | 2026-01-18 / 2026-01-19 |
| base | `736f09ffb94f3b102cd1f0b33ac246160289ce87` |
| image base | `swerebench/sweb.eval.x86_64.idaholab_1776_montepy-933_interface:latest` |
| F2P / P2P | 3 / 25 |
| test files | tests/test_geom_integration.py, tests/test_geometry.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
