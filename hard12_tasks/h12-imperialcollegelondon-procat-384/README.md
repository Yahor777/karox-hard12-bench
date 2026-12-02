# HARD12 task `h12-imperialcollegelondon-procat-384`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/384 |
| issue | #360 (created 2025-09-29) |
| PR created / merged | 2025-10-02 / 2025-10-06 |
| base | `f56079cb9ee226562c9dc0b77c5c89bc726f8480` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 1 / 8 |
| test files | tests/main/test_timeseries.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
