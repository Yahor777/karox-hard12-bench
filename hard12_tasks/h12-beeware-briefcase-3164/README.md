# HARD12 task `h12-beeware-briefcase-3164`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/3164 |
| issue | #2889 (created 2026-06-18) |
| PR created / merged | 2026-11-26 / 2026-11-30 |
| base | `bcaa5fd6c22ca02b4cb50762784fe571a7a93367` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 14 / 38 |
| test files | tests/platforms/macOS/app/package/test_notarize.py, tests/platforms/macOS/app/package/test_package_zip.py, tests/platforms/macOS/app/package/test_resume_notarization.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
