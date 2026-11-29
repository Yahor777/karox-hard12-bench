# HARD12 task `h12-scrapy-scrapy-6993`

| item | value |
|---|---|
| source | https://github.com/scrapy/scrapy/pull/6993 |
| issue | #6912 (created 2025-06-25) |
| PR created / merged | 2025-08-07 / 2026-02-06 |
| base | `2e53d90e4c69a3196e7725e993f97fb7752e8d26` |
| image base | `swerebench/sweb.eval.x86_64.scrapy_1776_scrapy-7351_interface:latest` |
| F2P / P2P | 4 / 100 |
| test files | tests/test_settings/__init__.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
