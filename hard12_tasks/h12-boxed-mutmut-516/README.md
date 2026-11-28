# HARD12 task `h12-boxed-mutmut-516`

| item | value |
|---|---|
| source | https://github.com/boxed/mutmut/pull/516 |
| issue | #515 (created 2026-05-04) |
| PR created / merged | 2026-05-08 / 2026-05-09 |
| base | `b24a12b3a3a625b4278644623fc6dec3342e7162` |
| image base | `swerebench/sweb.eval.x86_64.boxed_1776_mutmut-403:latest` |
| F2P / P2P | 5 / 0 |
| test files | tests/test_check_associations.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
