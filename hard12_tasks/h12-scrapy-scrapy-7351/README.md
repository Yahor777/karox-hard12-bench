# HARD12 task `h12-scrapy-scrapy-7351`

| item | value |
|---|---|
| source | https://github.com/scrapy/scrapy/pull/7351 |
| issue | #7293 (created 2026-02-26) |
| PR created / merged | 2026-03-24 / 2026-04-08 |
| base | `2b174e348d88d19dd32135e8e483c4eb784aeca8` |
| image base | `swerebench/sweb.eval.x86_64.scrapy_1776_scrapy-7351_interface:latest` |
| F2P / P2P | 2 / 11 |
| test files | tests/test_pqueues.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
