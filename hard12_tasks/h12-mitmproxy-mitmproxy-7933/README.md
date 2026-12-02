# HARD12 task `h12-mitmproxy-mitmproxy-7933`

| item | value |
|---|---|
| source | https://github.com/mitmproxy/mitmproxy/pull/7933 |
| issue | #7807 (created 2025-07-21) |
| PR created / merged | 2025-10-25 / 2025-10-30 |
| base | `3d3460a913cf578f5c1c226b8b13a8c2fb20d6d2` |
| image base | `swerebench/sweb.eval.x86_64.mitmproxy_1776_mitmproxy-7827:latest` |
| F2P / P2P | 1 / 14 |
| test files | test/mitmproxy/utils/test_strutils.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
