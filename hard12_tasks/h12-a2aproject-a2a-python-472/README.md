# HARD12 task `h12-a2aproject-a2a-python-472`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/472 |
| issue | #464 (created 2025-09-08) |
| PR created / merged | 2025-09-13 / 2025-09-17 |
| base | `5ec078830eccf2a72c4a467e520de70c3cbca68e` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 3 / 78 |
| test files | tests/server/events/test_event_queue.py, tests/server/request_handlers/test_default_request_handler.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
