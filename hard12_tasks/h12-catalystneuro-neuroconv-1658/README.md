# HARD12 task `h12-catalystneuro-neuroconv-1658`

| item | value |
|---|---|
| source | https://github.com/catalystneuro/neuroconv/pull/1658 |
| issue | #1459 (created 2025-08-05) |
| PR created / merged | 2026-02-11 / 2026-02-12 |
| base | `cf5317bf5bffe9d913273842498b638a72bdc6de` |
| image base | `swerebench/sweb.eval.x86_64.catalystneuro_1776_neuroconv-1406:latest` |
| F2P / P2P | 1 / 6 |
| test files | tests/test_modalities/test_ophys/test_ophys_interfaces.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
