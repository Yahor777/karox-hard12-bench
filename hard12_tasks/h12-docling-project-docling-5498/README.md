# HARD12 task `h12-docling-project-docling-5498`

| item | value |
|---|---|
| source | https://github.com/docling-project/docling/pull/5498 |
| issue | #5492 (created 2026-11-19) |
| PR created / merged | 2026-11-20 / 2026-11-24 |
| base | `311b68352d072d32831f39bd82b1804f1486e2c0` |
| image base | `swerebench/sweb.eval.x86_64.docling-project_1776_docling-2998:latest` |
| F2P / P2P | 4 / 62 |
| test files | tests/test_page_assemble_model.py, tests/test_readingorder_hyphenated_merges.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
