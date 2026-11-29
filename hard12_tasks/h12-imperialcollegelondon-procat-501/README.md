# HARD12 task `h12-imperialcollegelondon-procat-501`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/501 |
| issue | #465 (created 2025-11-18) |
| PR created / merged | 2025-12-17 / 2025-12-19 |
| base | `82e63890ce33142ee7dee14d0da99dd9aa0feff2` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 2 / 2 |
| test files | tests/main/test_models_utils.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
