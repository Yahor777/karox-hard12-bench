# HARD12 task `h12-imperialcollegelondon-procat-292`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/292 |
| issue | #282 (created 2025-08-14) |
| PR created / merged | 2025-08-21 / 2025-09-26 |
| base | `07d17801f3beb7be7fff6ccef7854e40a834fbf7` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 1 / 1 |
| test files | tests/main/test_plots.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
