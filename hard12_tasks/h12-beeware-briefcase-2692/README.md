# HARD12 task `h12-beeware-briefcase-2692`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2692 |
| issue | #2690 (created 2026-02-16) |
| PR created / merged | 2026-02-16 / 2026-02-23 |
| base | `9b75fe19e8d87d243e6224c5c9671c7b077b5a01` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 9 / 26 |
| test files | tests/platforms/macOS/app/test_create.py, tests/platforms/macOS/test_AppPackagesMergeMixin__find_binary_packages.py, tests/utils.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
