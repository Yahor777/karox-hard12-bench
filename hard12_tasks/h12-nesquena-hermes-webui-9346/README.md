# HARD12 task `h12-nesquena-hermes-webui-9346`

| item | value |
|---|---|
| source | https://github.com/nesquena/hermes-webui/pull/9346 |
| issue | #9322 (created 2026-11-23) |
| PR created / merged | 2026-11-24 / 2026-11-24 |
| base | `576b80380bfaeb0ae217fb89ec0796dfc9b3073c` |
| image base | `swerebench/sweb.eval.x86_64.nesquena_1776_hermes-webui-2056:latest` |
| F2P / P2P | 2 / 1 |
| test files | tests/test_issue9322_debug_log_no_yaml_snippet.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
