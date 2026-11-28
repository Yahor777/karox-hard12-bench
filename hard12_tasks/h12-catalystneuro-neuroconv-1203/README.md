# HARD12 task `h12-catalystneuro-neuroconv-1203`

| item | value |
|---|---|
| source | https://github.com/catalystneuro/neuroconv/pull/1203 |
| issue | #1202 (created 2025-02-15) |
| PR created / merged | 2025-02-15 / 2026-05-06 |
| base | `09284ef76eda964d6caf0ec69b40bb6205f447cc` |
| image base | `swerebench/sweb.eval.x86_64.catalystneuro_1776_neuroconv-1406:latest` |
| F2P / P2P | 4 / 0 |
| test files | docs/conversion_examples_gallery/conftest.py, tests/test_modalities/test_ecephys/test_mda_sorting_interface.py |

Fresh task: the fix post-dates the DeepSeek-V4.1-Flash-1017 checkpoint; agents have no internet during the agent phase (allowlist = docker bridge only).
