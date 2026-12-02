# HARD12 task `h12-imperialcollegelondon-procat-419`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/419 |
| issue | #417 (created 2025-10-15) |
| PR created / merged | 2025-10-15 / 2025-10-17 |
| base | `44c42c01bf45810984335d9698e60a19e837dc4e` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 6 / 22 |
| test files | tests/main/test_views.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
