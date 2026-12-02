# HARD12 task `h12-beeware-briefcase-3163`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/3163 |
| issue | #3125 (created 2026-11-02) |
| PR created / merged | 2026-11-25 / 2026-11-29 |
| base | `ee857845ce28b936fa6fa9d67c0e0e8fed1c2e21` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 23 / 70 |
| test files | tests/integrations/android_sdk/AndroidSDK/test__create_emulator.py, tests/integrations/android_sdk/AndroidSDK/test_create_emulator.py, tests/integrations/android_sdk/AndroidSDK/test_properties.py, tests/integrations/android_sdk/AndroidSDK/test_select_target_device.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
