# HARD12 task `h12-scrapy-scrapy-7450`

| item | value |
|---|---|
| source | https://github.com/scrapy/scrapy/pull/7450 |
| issue | #7445 (created 2026-04-21) |
| PR created / merged | 2026-04-22 / 2026-04-22 |
| base | `27092b2cb703f2910b0a255a1b8250623999e12c` |
| image base | `swerebench/sweb.eval.x86_64.scrapy_1776_scrapy-7351_interface:latest` |
| F2P / P2P | 6 / 0 |
| test files | tests/test_core_downloader.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
