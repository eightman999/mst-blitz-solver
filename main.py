# Parses all integers of each case file at once, builds (weight, u, v)
# edge tuples while skipping self-loops, sorts them by weight, then runs
# Kruskal's algorithm with a union-find using path halving and union by
# rank. Writes the total MST weight, or -1 when the graph is disconnected.
# The solver is deterministic; runtime is dominated by the edge sort.
import os

def solve():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(odir, exist_ok=True)
    for name in os.listdir(idir):
        if not name.endswith(".in"):
            continue
        a = list(map(int, open(os.path.join(idir, name), "rb").read().split()))
        n, m = a[0], a[1]
        edges = [(a[i + 2], a[i], a[i + 1]) for i in range(2, 2 + 3 * m, 3) if a[i] != a[i + 1]]
        edges.sort()
        parent = list(range(n))
        rank = [0] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        total = 0; used = 0
        for w, u, v in edges:
            ru = find(u); rv = find(v)
            if ru != rv:
                if rank[ru] < rank[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                if rank[ru] == rank[rv]:
                    rank[ru] += 1
                total += w; used += 1
                if used == n - 1:
                    break
        ans = total if used == n - 1 else -1
        if n == 1:
            ans = 0
        open(os.path.join(odir, name[:-3] + ".out"), "w").write(str(ans) + "\n")

solve()
