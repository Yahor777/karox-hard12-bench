# HARD12 task `h12-uxarray-uxarray-1918`

| item | value |
|---|---|
| source | https://github.com/UXARRAY/uxarray/pull/1918 |
| issue | #1766 (created 2026-09-16) |
| PR created / merged | 2026-11-23 / 2026-11-24 |
| base | `8eed1509e303be6a3e99d304cacd261e53e9c0bc` |
| image base | `swerebench/sweb.eval.x86_64.uxarray_1776_uxarray-1423:latest` |
| F2P / P2P | 1 / 3 |
| test files | test/core/test_repr.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
