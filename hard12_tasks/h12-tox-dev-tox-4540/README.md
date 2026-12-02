# HARD12 task `h12-tox-dev-tox-4540`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/4540 |
| issue | #4538 (created 2026-12-01) |
| PR created / merged | 2026-12-01 / 2026-12-01 |
| base | `72a3455d8db05963a9bca2161d394eb3b9ab8f06` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 2 / 34 |
| test files | tests/session/cmd/test_legacy.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
