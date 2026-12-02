# HARD12 task `h12-sympy-sympy-28450`

| item | value |
|---|---|
| source | https://github.com/sympy/sympy/pull/28450 |
| issue | #28438 (created 2025-09-30) |
| PR created / merged | 2025-10-03 / 2025-10-15 |
| base | `64f6a7cafb952016bb4f6ffeb1dff0b453a7a164` |
| image base | `swerebench/sweb.eval.x86_64.sympy_1776_sympy-28660:latest` |
| F2P / P2P | 2 / 49 |
| test files | sympy/solvers/ode/tests/test_ode.py, sympy/solvers/ode/tests/test_single.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
