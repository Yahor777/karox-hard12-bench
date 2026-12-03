# HARD12 task `h12-a2aproject-a2a-python-500`

| item | value |
|---|---|
| source | https://github.com/a2aproject/a2a-python/pull/500 |
| issue | #499 (created 2025-10-11) |
| PR created / merged | 2025-10-11 / 2025-11-24 |
| base | `dbc73e84020d9ca6dae2eca5bcf5820580ca2edf` |
| image base | `swerebench/sweb.eval.x86_64.a2aproject_1776_a2a-python-682_interface:latest` |
| F2P / P2P | 2 / 3 |
| test files | tests/client/test_base_client.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
