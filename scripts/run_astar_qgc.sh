#!/usr/bin/env bash
set -euo pipefail
PYTHONPATH=src python -m uip.main \
  --rows 30 --cols 40 --density 0.18 --snakes 8 --seed 42 \
  --start 1,1 --goal 28,38 --diag --cell 1.2 \
  --lat0 47.3977510 --lon0 8.5457530 --alt0 488.10 \
  --alt 12.0 --cruise 13.0 --hover 5.0 \
  --out outputs/demo_plan.plan
