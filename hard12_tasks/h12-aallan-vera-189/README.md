# HARD12 task `h12-aallan-vera-189`

| item | value |
|---|---|
| source | https://github.com/aallan/vera/pull/189 |
| issue | #154 (created 2026-03-01) |
| PR created / merged | 2026-03-03 / 2026-03-03 |
| base | `50d731062af0c957ff8f931cad049e79325de601` |
| image base | `swerebench/sweb.eval.x86_64.aallan_1776_vera-662_interface:latest` |
| F2P / P2P | 3 / 339 |
| test files | tests/test_codegen.py, tests/test_codegen_monomorphize.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
