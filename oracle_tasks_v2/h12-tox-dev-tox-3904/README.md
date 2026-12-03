# HARD12 task `h12-tox-dev-tox-3904`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/3904 |
| issue | #3903 (created 2026-03-25) |
| PR created / merged | 2026-03-26 / 2026-03-27 |
| base | `106f036cdc6f7240380773e66d281bff7eaf1149` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 2 / 165 |
| test files | tests/config/loader/ini/test_factor.py, tests/config/source/test_toml_pyproject.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
