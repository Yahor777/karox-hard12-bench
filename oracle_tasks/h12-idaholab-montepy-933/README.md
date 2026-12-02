# HARD12 task `h12-idaholab-montepy-933`

| item | value |
|---|---|
| source | https://github.com/idaholab/MontePy/pull/933 |
| issue | #902 (created 2026-02-19) |
| PR created / merged | 2026-03-20 / 2026-04-02 |
| base | `fbc03d10eb552cf82acc788ef70d120adec8130c` |
| image base | `swerebench/sweb.eval.x86_64.idaholab_1776_montepy-933_interface:latest` |
| F2P / P2P | 6 / 41 |
| test files | tests/test_universe.py, tests/test_universe_integration.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
