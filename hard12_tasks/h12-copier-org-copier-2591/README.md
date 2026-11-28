# HARD12 task `h12-copier-org-copier-2591`

| item | value |
|---|---|
| source | https://github.com/copier-org/copier/pull/2591 |
| issue | #2589 (created 2026-04-08) |
| PR created / merged | 2026-04-09 / 2026-04-09 |
| base | `e1dac393c08186c350ad5a1a0c43955bd85cd152` |
| image base | `swerebench/sweb.eval.x86_64.copier-org_1776_copier-2646:latest` |
| F2P / P2P | 2 / 198 |
| test files | tests/test_copy.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
