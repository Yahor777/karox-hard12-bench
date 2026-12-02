# HARD12 task `h12-beeware-briefcase-2527`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2527 |
| issue | #2337 (created 2025-06-12) |
| PR created / merged | 2025-10-22 / 2025-10-23 |
| base | `8ea4a0e80dae6e7d8df1701a6c50e7d760168b1a` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 6 / 18 |
| test files | tests/commands/new/test_build_gui_context.py, tests/platforms/web/static/conftest.py, tests/platforms/web/static/test_build.py, tests/platforms/web/static/test_build__handle_legacy_css.py, tests/platforms/web/static/test_build__process_wheel.py, tests/platforms/web/static/test_create.py, tests/platforms/web/static/test_package.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
