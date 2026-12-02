# HARD12 task `h12-copier-org-copier-2375`

| item | value |
|---|---|
| source | https://github.com/copier-org/copier/pull/2375 |
| issue | #2298 (created 2025-08-26) |
| PR created / merged | 2025-10-27 / 2025-10-27 |
| base | `e82ac24273784fe603a798f94fa41943013fef78` |
| image base | `swerebench/sweb.eval.x86_64.copier-org_1776_copier-2646:latest` |
| F2P / P2P | 1 / 196 |
| test files | tests/test_copy.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
