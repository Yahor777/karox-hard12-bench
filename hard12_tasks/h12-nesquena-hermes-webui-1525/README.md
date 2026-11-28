# HARD12 task `h12-nesquena-hermes-webui-1525`

| item | value |
|---|---|
| source | https://github.com/nesquena/hermes-webui/pull/1525 |
| issue | #1471 (created 2026-05-02) |
| PR created / merged | 2026-05-03 / 2026-05-03 |
| base | `9e31a2ac65c3fa7c26a733e213a308aa4a04f992` |
| image base | `swerebench/sweb.eval.x86_64.nesquena_1776_hermes-webui-2056:latest` |
| F2P / P2P | 5 / 0 |
| test files | tests/test_stale_stream_cleanup.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
