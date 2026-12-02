# HARD12 task `h12-terrapower-armi-2285`

| item | value |
|---|---|
| source | https://github.com/terrapower/armi/pull/2285 |
| issue | #2284 (created 2025-09-17) |
| PR created / merged | 2025-09-17 / 2025-09-18 |
| base | `ab095e619e15be5f07e456c77e7df84221cde5c8` |
| image base | `swerebench/sweb.eval.x86_64.terrapower_1776_armi-2285:latest` |
| F2P / P2P | 1 / 24 |
| test files | armi/settings/tests/test_settings.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
