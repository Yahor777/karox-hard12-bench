# HARD12 task `h12-nesquena-hermes-webui-9354`

| item | value |
|---|---|
| source | https://github.com/nesquena/hermes-webui/pull/9354 |
| issue | #8905 (created 2026-11-07) |
| PR created / merged | 2026-11-25 / 2026-11-25 |
| base | `eb5c68f5f93f4d84c5ab78685f99f823fed0ddc0` |
| image base | `swerebench/sweb.eval.x86_64.nesquena_1776_hermes-webui-2056:latest` |
| F2P / P2P | 6 / 79 |
| test files | tests/test_gateway_session_transport.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
