# HARD12 task `h12-scrapy-scrapy-7259`

| item | value |
|---|---|
| source | https://github.com/scrapy/scrapy/pull/7259 |
| issue | #7189 (created 2025-12-16) |
| PR created / merged | 2026-02-14 / 2026-03-24 |
| base | `d42b23d78a4f14e53837b67cdec527c4c9c48dee` |
| image base | `swerebench/sweb.eval.x86_64.scrapy_1776_scrapy-7351_interface:latest` |
| F2P / P2P | 3 / 725 |
| test files | tests/test_command_check.py, tests/test_command_crawl.py, tests/test_command_fetch.py, tests/test_command_parse.py, tests/test_command_runspider.py, tests/test_command_shell.py, tests/test_commands.py, tests/test_core_downloader.py, tests/test_crawler.py, tests/test_downloader_handler_httpx.py, tests/test_downloader_handler_twisted_ftp.py, tests/test_downloader_handler_twisted_http10.py, tests/test_downloader_handler_twisted_http11.py, tests/test_downloader_handler_twisted_http2.py, tests/test_downloaderslotssettings.py, tests/test_engine.py, tests/test_engine_loop.py, tests/test_extension_periodic_log.py, tests/test_extension_telnet.py, tests/test_feedexport.py, tests/test_feedexport_batch.py, tests/test_feedexport_storages.py, tests/test_http2_client_protocol.py, tests/test_logstats.py, tests/test_mail.py, tests/test_pipeline_files.py, tests/test_pipelines.py, tests/test_pqueues.py, tests/test_scheduler.py, tests/test_spidermiddleware_process_start.py, tests/test_utils_asyncio.py, tests/test_utils_defer.py, tests/test_utils_reactor.py, tests/test_webclient.py, tests/test_zz_resources.py, tests/utils/__init__.py, tests/utils/decorators.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
