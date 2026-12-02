# HARD12 task `h12-tox-dev-tox-4487`

| item | value |
|---|---|
| source | https://github.com/tox-dev/tox/pull/4487 |
| issue | #4484 (created 2026-11-30) |
| PR created / merged | 2026-11-30 / 2026-12-01 |
| base | `8ae8b182fde8d9f5307df8293921b5bfff199cba` |
| image base | `swerebench/sweb.eval.x86_64.tox-dev_1776_tox-3931:latest` |
| F2P / P2P | 10 / 70 |
| test files | tests/tox_env/python/virtual_env/package/conftest.py, tests/tox_env/python/virtual_env/package/test_package_cmd_builder.py, tests/tox_env/python/virtual_env/package/test_python_package_util.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
