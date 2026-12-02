# HARD12 task `h12-copier-org-copier-2936`

| item | value |
|---|---|
| source | https://github.com/copier-org/copier/pull/2936 |
| issue | #2934 (created 2026-11-24) |
| PR created / merged | 2026-11-24 / 2026-11-24 |
| base | `34ec3db254d86c15d14dabb9c92cad66d7389114` |
| image base | `swerebench/sweb.eval.x86_64.copier-org_1776_copier-2646:latest` |
| F2P / P2P | 3 / 102 |
| test files | tests/test_migrations.py, tests/test_updatediff.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
