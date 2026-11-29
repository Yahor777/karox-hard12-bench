# HARD12 task `h12-scrapy-scrapy-7255`

| item | value |
|---|---|
| source | https://github.com/scrapy/scrapy/pull/7255 |
| issue | #6820 (created 2025-05-21) |
| PR created / merged | 2026-02-13 / 2026-02-19 |
| base | `ccfa052fa19f712355fb17b863e8ff77f34ff3ac` |
| image base | `swerebench/sweb.eval.x86_64.scrapy_1776_scrapy-7351_interface:latest` |
| F2P / P2P | 1 / 1 |
| test files | tests/test_cmdline_crawl_with_pipeline/__init__.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
