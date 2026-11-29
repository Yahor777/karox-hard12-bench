# HARD12 task `h12-a2aproject-a2a-python-611`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/611 |
| issue | #604 (created 2026-01-02) |
| PR created / merged | 2026-01-08 / 2026-01-29 |
| base | `12fd75cf7fca19e9102ebe881b8a01451eecb20e` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 3 / 14 |
| test files | tests/utils/test_telemetry.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
