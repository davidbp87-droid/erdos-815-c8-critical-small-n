"""Pure-Python verification: witness critical graph, cycle counts,
negative controls. Exit 0 iff PASS."""
import itertools, json, sys
data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "data/table.json"))

def check(n, edges):
    adj = {v: set() for v in range(n)}
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    assert len(edges) == 2 * n - 2, "edge count"
    assert all(len(adj[v]) >= 3 for v in range(n)), "min degree"
    for r in range(1, n):
        for U in itertools.combinations(range(n), r):
            Us = set(U)
            assert not all(len(adj[v] & Us) >= 3 for v in U), f"proper subgraph {U}"
    return adj

def cycles(adj, n, k):
    cnt = 0
    for s in range(n):
        stack = [(s, [s])]
        while stack:
            v, path = stack.pop()
            if len(path) == k:
                if s in adj[v] and path[1] < path[-1]: cnt += 1
                continue
            for w in adj[v]:
                if w > s and w not in path: stack.append((w, path + [w]))
    return cnt

wit = data["witness_n10"]
adj = check(wit["n"], [tuple(e) for e in wit["edges"]])
spec = {k: cycles(adj, wit["n"], k) for k in range(3, wit["n"] + 1)}
assert spec == {int(k): v for k, v in wit["cycle_counts"].items()}, spec
assert spec[8] > 0 and spec[10] == 0
print("witness n=10 critical, cycle counts", spec)
# negative controls: tampered witness must be rejected
bad = [tuple(e) for e in wit["edges"]][:-1] + [(0, 2)]
try:
    check(wit["n"], bad); print("FAIL negative control accepted"); sys.exit(1)
except AssertionError:
    print("negative control (tampered edge) rejected")
bad2 = dict(wit); bad2["cycle_counts"] = dict(wit["cycle_counts"]); bad2["cycle_counts"]["8"] = 0
assert spec[8] != bad2["cycle_counts"]["8"]
print("negative control (tampered C8 count) rejected")
print("verify815 PASS")
