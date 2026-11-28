# HARD12 task `h12-beeware-briefcase-2796`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2796 |
| issue | #1895 (created 2024-07-03) |
| PR created / merged | 2026-04-12 / 2026-04-15 |
| base | `20651385430555d9725968d4a8cdc4359bc55497` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 4 / 9 |
| test files | tests/integrations/android_sdk/AndroidSDK/test_list_installed_images.py, tests/integrations/android_sdk/AndroidSDK/test_verify_system_image.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
