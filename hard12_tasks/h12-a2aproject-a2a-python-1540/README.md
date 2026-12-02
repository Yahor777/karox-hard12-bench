# HARD12 task `h12-a2aproject-a2a-python-1540`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/1540 |
| issue | #1478 (created 2026-11-16) |
| PR created / merged | 2026-11-27 / 2026-11-30 |
| base | `af9622b7c0a6bd94bb6a89edd3ba3db1fefc96a8` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 2 / 47 |
| test files | tests/client/test_card_resolver.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
