# HARD12 task `h12-a2aproject-a2a-python-498`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/498 |
| issue | #497 (created 2025-10-10) |
| PR created / merged | 2025-10-10 / 2025-10-15 |
| base | `ba24eadb5b6fcd056a008e4cbcef03b3f72a37c3` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 1 / 56 |
| test files | tests/server/request_handlers/test_default_request_handler.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
