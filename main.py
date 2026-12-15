"""Fast Kruskal minimum-spanning-tree solver.

Every ``*.in`` file in the input directory describes one weighted
undirected graph: the first two integers are ``n`` (vertex count) and
``m`` (edge count), followed by ``m`` ``u v w`` triples.  For each case
the total weight of a minimum spanning tree is written to a same-named
``.out`` file in the output directory, or ``-1`` when the graph is not
connected.

Input and output directories come from the ``MAKEFUN_INPUT_DIR`` and
``MAKEFUN_OUTPUT_DIR`` environment variables, defaulting to ``/input``
and ``/output``.
"""

import os


class DisjointSet:
    """Union-find with path halving and union by rank."""

    __slots__ = ("parent", "rank")

    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x):
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        rank = self.rank
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        return True


def load_graph(path):
    """Return ``(n, edges)`` where edges are ``(weight, u, v)`` triples."""
    with open(path, "rb") as f:
        values = list(map(int, f.read().split()))
    n, m = values[0], values[1]
    edges = []
    for i in range(m):
        u, v, w = values[3 * i + 2], values[3 * i + 3], values[3 * i + 4]
        if u != v:
            edges.append((w, u, v))
    return n, edges


def mst_weight(n, edges):
    """Total MST weight via Kruskal, or ``-1`` if the graph is disconnected."""
    edges.sort()
    dsu = DisjointSet(n)
    total = 0
    used = 0
    for w, u, v in edges:
        if dsu.union(u, v):
            total += w
            used += 1
            if used == n - 1:
                break
    if n == 1:
        return 0
    return total if used == n - 1 else -1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(input_dir):
        if not name.endswith(".in"):
            continue
        n, edges = load_graph(os.path.join(input_dir, name))
        answer = mst_weight(n, edges)
        out_path = os.path.join(output_dir, name[:-3] + ".out")
        with open(out_path, "w") as f:
            f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
