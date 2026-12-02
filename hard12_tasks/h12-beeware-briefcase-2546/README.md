# HARD12 task `h12-beeware-briefcase-2546`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2546 |
| issue | #2490 (created 2025-09-26) |
| PR created / merged | 2025-11-01 / 2025-11-04 |
| base | `064d9cf2c4e2407193d21ca6bc76e53b4b4c9aff` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 3 / 21 |
| test files | tests/platforms/linux/system/test_mixin__verify_system_python.py, tests/platforms/linux/system/test_run.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
