# HARD12 task `h12-copier-org-copier-2587`

| item | value |
|---|---|
| source | https://github.com/copier-org/copier/pull/2587 |
| issue | #1522 (created 2024-02-20) |
| PR created / merged | 2026-04-08 / 2026-04-21 |
| base | `e3efdafe16eed093e30e68ab14c6800718db0e35` |
| image base | `swerebench/sweb.eval.x86_64.copier-org_1776_copier-2646:latest` |
| F2P / P2P | 3 / 1 |
| test files | tests/test_jinja2_undefined.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
