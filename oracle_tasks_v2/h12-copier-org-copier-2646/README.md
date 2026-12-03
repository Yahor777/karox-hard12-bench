# HARD12 task `h12-copier-org-copier-2646`

| item | value |
|---|---|
| source | https://github.com/copier-org/copier/pull/2646 |
| issue | #2644 (created 2026-04-29) |
| PR created / merged | 2026-04-30 / 2026-04-30 |
| base | `e05ddfec08bc580d3e7b6a2a3e7cb18b6c761ba5` |
| image base | `swerebench/sweb.eval.x86_64.copier-org_1776_copier-2646:latest` |
| F2P / P2P | 1 / 6 |
| test files | tests/test_cleanup.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
