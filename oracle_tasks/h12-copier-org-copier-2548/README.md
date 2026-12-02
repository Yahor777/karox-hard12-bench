# HARD12 task `h12-copier-org-copier-2548`

| item | value |
|---|---|
| source | https://github.com/copier-org/copier/pull/2548 |
| issue | #2544 (created 2026-03-11) |
| PR created / merged | 2026-03-12 / 2026-03-12 |
| base | `4c419a823b7262ca8c4c4378938fbf5cd08fc8f3` |
| image base | `swerebench/sweb.eval.x86_64.copier-org_1776_copier-2646:latest` |
| F2P / P2P | 1 / 52 |
| test files | tests/test_check_update.py, tests/test_cli.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
