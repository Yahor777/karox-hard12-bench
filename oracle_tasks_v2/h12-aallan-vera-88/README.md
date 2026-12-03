# HARD12 task `h12-aallan-vera-88`

| item | value |
|---|---|
| source | https://github.com/aallan/vera/pull/88 |
| issue | #44 (created 2026-02-24) |
| PR created / merged | 2026-02-26 / 2026-02-26 |
| base | `3b62919da327fe028923d5e632dee70dfd624ad9` |
| image base | `swerebench/sweb.eval.x86_64.aallan_1776_vera-662_interface:latest` |
| F2P / P2P | 3 / 374 |
| test files | tests/test_codegen.py, tests/test_verifier.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
