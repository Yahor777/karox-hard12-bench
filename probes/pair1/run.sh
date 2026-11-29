#!/usr/bin/env bash
# pair1 probe (KaroX-6/bench/prereg_pair1.md): 4 judge samples per case, Haiku 5.5 on the Anthropic API.
set -euo pipefail
python3 scripts/pair_probe.py probes/pair1 out 4
