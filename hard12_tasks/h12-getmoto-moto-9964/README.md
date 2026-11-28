# HARD12 task `h12-getmoto-moto-9964`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9964 |
| issue | #9907 (created 2026-03-24) |
| PR created / merged | 2026-04-07 / 2026-04-27 |
| base | `4bf7a02f645a5cc9cecf07bc2e9b9e7fff7ed84e` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 151 |
| test files | tests/test_kms/test_kms.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
