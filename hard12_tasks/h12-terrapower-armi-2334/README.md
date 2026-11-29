# HARD12 task `h12-terrapower-armi-2334`

| item | value |
|---|---|
| source | https://github.com/terrapower/armi/pull/2334 |
| issue | #2333 (created 2025-10-21) |
| PR created / merged | 2025-10-21 / 2025-11-18 |
| base | `b5764b1bb8210832912eb3a59d3d63e721634533` |
| image base | `swerebench/sweb.eval.x86_64.terrapower_1776_armi-2285:latest` |
| F2P / P2P | 1 / 7 |
| test files | armi/tests/test_plugins.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
