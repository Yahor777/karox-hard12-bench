# HARD12 task `h12-unit8co-darts-3065`

| item | value |
|---|---|
| source | https://github.com/unit8co/darts/pull/3065 |
| issue | #2880 (created 2025-08-26) |
| PR created / merged | 2026-04-10 / 2026-04-16 |
| base | `6bfda77e4afc9c123740ab6cc52ca39a7ab92d84` |
| image base | `swerebench/sweb.eval.x86_64.unit8co_1776_darts-3065:latest` |
| F2P / P2P | 4 / 8 |
| test files | darts/tests/dataprocessing/transformers/test_static_covariates_transformer.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
