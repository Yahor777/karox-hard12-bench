# HARD12 task `h12-imperialcollegelondon-procat-479`

| item | value |
|---|---|
| source | https://github.com/ImperialCollegeLondon/proCAT/pull/479 |
| issue | #464 (created 2025-11-18) |
| PR created / merged | 2025-11-25 / 2025-12-01 |
| base | `7d63b3b84dfb564693df654b2452605b303d9833` |
| image base | `swerebench/sweb.eval.x86_64.imperialcollegelondon_1776_procat-503:latest` |
| F2P / P2P | 2 / 0 |
| test files | tests/main/test_models_utils.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
