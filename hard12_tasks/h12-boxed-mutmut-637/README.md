# HARD12 task `h12-boxed-mutmut-637`

| item | value |
|---|---|
| source | https://github.com/boxed/mutmut/pull/637 |
| issue | #596 (created 2026-10-11) |
| PR created / merged | 2026-11-13 / 2026-11-28 |
| base | `6837b3c3ab0cfa4f5488f68adbd1bb26f68b8eb8` |
| image base | `swerebench/sweb.eval.x86_64.boxed_1776_mutmut-403:latest` |
| F2P / P2P | 11 / 3 |
| test files | tests/test_call_stack_reentrancy.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
