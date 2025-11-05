import os, argparse, json, random
import numpy as np
from uip.planner.astar import a_star
from uip.geo.ll_from_local import enu_to_ll
from uip.export.qgc import write_qgc_plan

def build_random_grid(R=30, C=40, density=0.2, snakes=6, seed=2025):
    random.seed(seed); np.random.seed(seed)
    g = (np.random.rand(R,C) < density).astype(int)
    # 造几条“蛇形”障碍，让路线更曲折
    for s in range(snakes):
        r = random.randrange(R); c = random.randrange(C)
        for _ in range(random.randrange(12,20)):
            g[r,c]=1
            r = max(0, min(R-1, r + random.choice([-1,0,1])))
            c = max(0, min(C-1, c + random.choice([-1,0,1])))
    return g.tolist()

def parse_rc(s):
    r,c = s.split(","); return (int(r),int(c))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=int, default=30)
    ap.add_argument("--cols", type=int, default=40)
    ap.add_argument("--density", type=float, default=0.18)
    ap.add_argument("--snakes", type=int, default=8)
    ap.add_argument("--seed", type=int, default=2025)
    ap.add_argument("--start", type=str, default="1,1")
    ap.add_argument("--goal",  type=str, default="28,38")
    ap.add_argument("--diag",  action="store_true")
    ap.add_argument("--cell",  type=float, default=1.2, help="米/格")
    # Home & 高度（不超过20m）
    ap.add_argument("--lat0",  type=float, required=True)
    ap.add_argument("--lon0",  type=float, required=True)
    ap.add_argument("--alt0",  type=float, required=True)
    ap.add_argument("--alt",   type=float, default=12.0)
    ap.add_argument("--cruise",type=float, default=13.0)
    ap.add_argument("--hover", type=float, default=5.0)
    ap.add_argument("--out",   type=str,   default="outputs/demo_plan.plan")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)

    grid = build_random_grid(args.rows, args.cols, args.density, args.snakes, args.seed)

    s = parse_rc(args.start)
    t = parse_rc(args.goal)
    # 若起终点落在障碍上，吸附到最近可行格
    def nearest_free(p):
        from collections import deque
        R,C=len(grid),len(grid[0])
        if grid[p[0]][p[1]]==0: return p
        q=deque([p]); vis={p}
        while q:
            r,c=q.popleft()
            for nr in [r-1,r,r+1]:
                for nc in [c-1,c,c+1]:
                    if not (0<=nr<R and 0<=nc<C): continue
                    if (nr,nc) in vis: continue
                    vis.add((nr,nc))
                    if grid[nr][nc]==0: return (nr,nc)
                    q.append((nr,nc))
        return p
    s = nearest_free(s); t = nearest_free(t)

    path = a_star(grid, s, t, diag=args.diag)
    if not path:
        print("[FAIL] A* 无法到达，请换 seed/起终点/密度")
        return

    # 栅格 -> ENU(m) -> WGS84
    cell = args.cell
    way_llh=[]
    for (r,c) in path:
        x = c*cell   # 东向
        y = r*cell   # 北向
        lat, lon = enu_to_ll(args.lat0, args.lon0, x, y)
        way_llh.append((lat, lon, min(args.alt, 20.0)))  # 确保不超过 20m

    home = (args.lat0, args.lon0, args.alt0)
    write_qgc_plan(way_llh, home, args.cruise, args.hover, args.out)
    print(f"[OK] plan 写入: {args.out}  | 航点数: {len(way_llh)}")

if __name__ == "__main__":
    main()
