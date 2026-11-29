# HARD12 task `h12-sympy-sympy-28967`

| item | value |
|---|---|
| source | https://github.com/sympy/sympy/pull/28967 |
| issue | #27832 (created 2025-03-27) |
| PR created / merged | 2026-01-17 / 2026-01-26 |
| base | `30afbe52cebf2b03bab230320b9c67c9e1b96711` |
| image base | `swerebench/sweb.eval.x86_64.sympy_1776_sympy-28660:latest` |
| F2P / P2P | 3 / 248 |
| test files | sympy/core/tests/test_sympify.py, sympy/parsing/tests/test_sympy_parser.py, sympy/polys/tests/test_polytools.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
