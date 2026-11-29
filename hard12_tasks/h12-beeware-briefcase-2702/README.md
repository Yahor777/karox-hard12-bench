# HARD12 task `h12-beeware-briefcase-2702`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2702 |
| issue | #2700 (created 2026-02-18) |
| PR created / merged | 2026-02-19 / 2026-02-21 |
| base | `ac7e307c10ecac893f8bf00bb3f2c2caa7fcc39f` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 7 / 3 |
| test files | tests/platforms/linux/test_LocalRequirementsMixin.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
