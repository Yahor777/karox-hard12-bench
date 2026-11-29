# HARD12 task `h12-a2aproject-a2a-python-682`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/682 |
| issue | #674 (created 2026-02-08) |
| PR created / merged | 2026-02-11 / 2026-02-12 |
| base | `c91d4fba517190d8f7c76b42ea26914a4275f1d5` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 2 / 5 |
| test files | tests/client/test_base_client.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
