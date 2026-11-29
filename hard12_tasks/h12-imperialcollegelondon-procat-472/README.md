# HARD12 task `h12-imperialcollegelondon-procat-472`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/472 |
| issue | #15 (created 2025-04-30) |
| PR created / merged | 2025-11-21 / 2025-12-01 |
| base | `9a8e8f4baed360b3082264669e743766dcc091a0` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 4 / 32 |
| test files | tests/main/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
