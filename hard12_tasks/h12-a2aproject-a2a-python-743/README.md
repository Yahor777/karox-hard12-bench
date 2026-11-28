# HARD12 task `h12-a2aproject-a2a-python-743`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/743 |
| issue | #720 (created 2026-02-20) |
| PR created / merged | 2026-02-26 / 2026-03-18 |
| base | `fd0a1bd8f6a8529509a797e7b396775e88b741cc` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 2 / 26 |
| test files | tests/server/events/test_event_queue.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
