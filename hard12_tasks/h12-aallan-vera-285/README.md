# HARD12 task `h12-aallan-vera-285`

| item | value |
|---|---|
| source | https://github.com/aallan/vera/pull/285 |
| issue | #283 (created 2026-03-11) |
| PR created / merged | 2026-03-12 / 2026-03-12 |
| base | `5259808ba27f13766fd4bdd921e46499fa1c9ba0` |
| image base | `swerebench/sweb.eval.x86_64.aallan_1776_vera-662_interface:latest` |
| F2P / P2P | 6 / 112 |
| test files | tests/test_readme.py, tests/test_verifier.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
