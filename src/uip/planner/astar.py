from heapq import heappush, heappop
def neighbors4(r,c): 
    return [(r-1,c),(r+1,c),(r,c-1),(r,c+1)]
def neighbors8(r,c):
    return [(r-1,c),(r+1,c),(r,c-1),(r,c+1),
            (r-1,c-1),(r-1,c+1),(r+1,c-1),(r+1,c+1)]

def a_star(grid, start, goal, diag=True):
    R, C = len(grid), len(grid[0])
    def inb(p): 
        r,c = p; return 0<=r<R and 0<=c<C
    def free(p): 
        r,c = p; return grid[r][c]==0
    nbrs = neighbors8 if diag else neighbors4
    def h(p):
        # octile / manhattan
        (r1,c1),(r2,c2)=p,goal
        dr,dc = abs(r1-r2), abs(c1-c2)
        return (dr+dc) if not diag else (max(dr,dc)+(2**0.5-1)*min(dr,dc))

    if not inb(start) or not inb(goal) or not free(start) or not free(goal):
        return None

    openq=[]; heappush(openq,(h(start),0,start))
    g={start:0}; came={}
    while openq:
        _,cost,u = heappop(openq)
        if u==goal:
            path=[u]
            while u in came: u=came[u]; path.append(u)
            return path[::-1]
        for v in nbrs(*u):
            if not inb(v) or not free(v): continue
            step = (2**0.5 if (v[0]!=u[0] and v[1]!=u[1]) else 1.0) if diag else 1.0
            nv = g[u]+step
            if nv < g.get(v,1e18):
                g[v]=nv; came[v]=u
                heappush(openq,(nv+h(v), nv, v))
    return None
