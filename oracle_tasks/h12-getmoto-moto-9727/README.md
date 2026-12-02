# HARD12 task `h12-getmoto-moto-9727`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9727 |
| issue | #9726 (created 2026-02-09) |
| PR created / merged | 2026-02-09 / 2026-02-14 |
| base | `205025bdfc302aec5e2f2eed20f1b58830b24914` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 30 |
| test files | tests/test_dynamodb/test_dynamodb_query.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
