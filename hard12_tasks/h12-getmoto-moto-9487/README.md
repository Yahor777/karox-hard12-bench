# HARD12 task `h12-getmoto-moto-9487`

| item | value |
|---|---|
| source | https://github.com/getmoto/moto/pull/9487 |
| issue | #9435 (created 2025-11-02) |
| PR created / merged | 2025-11-18 / 2025-11-18 |
| base | `6085b0ba55b4d65c9e60d80f741141d73dc0913a` |
| image base | `swerebench/sweb.eval.x86_64.getmoto_1776_moto-9903:latest` |
| F2P / P2P | 1 / 0 |
| test files | tests/test_core/test_auth_context_manager.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
