import os, argparse, yaml
from uip.utils.seed import set_global_seed

def main(cfg: dict):
    set_global_seed(int(cfg.get("seed", 2025)))
    out_dir = cfg.get("output_dir", "outputs/run")
    os.makedirs(out_dir, exist_ok=True)

    print("=== Config Summary ===")
    for k, v in cfg.items():
        print(f"{k}: {v}")
    print(f"[ok] seed fixed: {cfg.get('seed')}, outputs -> {out_dir}")

def _parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True, help="path to YAML config")
    return ap.parse_args()

if __name__ == "__main__":
    args = _parse()
    with open(args.config, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    main(cfg)
