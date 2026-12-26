"""CP-SAT feasibility: degree-3-critical graph on n vertices with no C_k.
Usage: python3 solve815.py n:k:seconds [...]
Requires ortools (pip install ortools). Solver-trusted infeasibility.
"""
import itertools, sys
from ortools.sat.python import cp_model

def solve(n, ks, timelimit):
    edges = list(itertools.combinations(range(n), 2))
    eix = {e: i for i, e in enumerate(edges)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(len(edges))]
    m.Add(sum(x) == 2 * n - 2)
    for v in range(n):
        m.Add(sum(x[eix[e]] for e in edges if v in e) >= 3)
    for v in range(n - 1):  # degree ordering, valid by relabelling
        m.Add(sum(x[eix[e]] for e in edges if v in e)
              >= sum(x[eix[e]] for e in edges if v + 1 in e))
    for r in range(4, n):  # criticality: every proper U has a vertex of deg_U <= 2
        for U in itertools.combinations(range(n), r):
            Us = set(U); ys = []
            for v in U:
                y = m.NewBoolVar("y"); ys.append(y)
                degU = sum(x[eix[e]] for e in edges
                           if v in e and e[0] in Us and e[1] in Us)
                m.Add(degU <= 2 + len(U) * (1 - y))
            m.Add(sum(ys) >= 1)
    for k in ks:
        if k > n: continue
        for verts in itertools.combinations(range(n), k):
            for perm in itertools.permutations(verts[1:]):
                if perm[0] > perm[-1]: continue
                cyc = (verts[0],) + perm
                m.Add(sum(x[eix[tuple(sorted((cyc[i], cyc[(i + 1) % k])))]]
                          for i in range(k)) <= k - 1)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = timelimit
    s.parameters.num_search_workers = 4
    st = s.Solve(m)
    print(n, ks, s.StatusName(st), "time", round(s.WallTime(), 1), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [edges[i] for i in range(len(edges)) if s.Value(x[i])]
        print("FOUND", sel, flush=True)
    return s.StatusName(st)

if __name__ == "__main__":
    for spec in sys.argv[1:]:
        n, ks, t = spec.split(":")
        solve(int(n), [int(a) for a in ks.split(",") if a], float(t))
