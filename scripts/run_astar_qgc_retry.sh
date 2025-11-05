#!/usr/bin/env bash
set -euo pipefail
OUT=outputs/demo_plan.plan
rm -f "$OUT"
for SEED in 3 5 7 11 13 17 19 23 29 31 37 41; do
  echo "[try] seed=$SEED"
  PYTHONPATH=src python -m uip.main \
    --rows 30 --cols 40 --density 0.16 --snakes 7 --seed $SEED \
    --start 1,1 --goal 28,38 --diag --cell 1.2 \
    --lat0 47.3977510 --lon0 8.5457530 --alt0 488.10 \
    --alt 12.0 --cruise 13.0 --hover 5.0 \
    --out "$OUT" && { echo "[OK] $OUT"; exit 0; }
done
echo "[FAIL] 多个 seed 仍未找到可达路径，请降低 density 或 snakes"
exit 1
