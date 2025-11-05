#!/usr/bin/env bash
set -euo pipefail

CFG=${1:-configs/default.yaml}

echo "[run_eval] using config: $CFG"
python -m uip.main --config "$CFG"
