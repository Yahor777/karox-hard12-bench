# HARD12 task `h12-beeware-briefcase-2738`

| item | value |
|---|---|
| source | https://github.com/beeware/briefcase/pull/2738 |
| issue | #2154 (created 2025-02-13) |
| PR created / merged | 2026-03-14 / 2026-03-25 |
| base | `450c0a8913ff11d342ba6f2e25acd5a3a368064d` |
| image base | `swerebench/sweb.eval.x86_64.beeware_1776_briefcase-2651:latest` |
| F2P / P2P | 39 / 0 |
| test files | tests/config/test_validate_document_type_config.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
