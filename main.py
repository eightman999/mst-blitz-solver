"""Kruskal-based minimum spanning tree solver.

Each ``*.in`` file found in the input directory encodes a single
weighted undirected graph: the header holds ``n`` (number of vertices)
and ``m`` (number of edges), then ``m`` lines of ``u v w`` triples
follow.  For every input file the weight of a minimum spanning tree is
emitted to a same-stemmed ``*.out`` file in the output directory; a
disconnected graph produces ``-1``.

The directories are taken from ``MAKEFUN_INPUT_DIR`` and
``MAKEFUN_OUTPUT_DIR`` and default to ``/input`` and ``/output``.
"""

import os


def _find(parent, x):
    """Root of ``x`` with path halving along the way."""
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def kruskal_total(n, edges):
    """Weight of an MST over ``edges`` (``(w, u, v)``) or ``-1``."""
    parent = list(range(n))
    rank = [0] * n

    total = 0
    used = 0
    for w, u, v in sorted(edges):
        ru = _find(parent, u)
        rv = _find(parent, v)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += w
        used += 1
        if used == n - 1:
            break

    if n == 1:
        return 0
    return total if used == n - 1 else -1


def read_edges(path):
    """Parse a case file into ``(n, [(w, u, v), ...])``, dropping loops."""
    with open(path, "rb") as f:
        tokens = f.read().split()
    n = int(tokens[0])
    m = int(tokens[1])
    edges = []
    pos = 2
    for _ in range(m):
        u = int(tokens[pos])
        v = int(tokens[pos + 1])
        w = int(tokens[pos + 2])
        pos += 3
        if u != v:
            edges.append((w, u, v))
    return n, edges


def solve_file(in_path, out_path):
    n, edges = read_edges(in_path)
    answer = kruskal_total(n, edges)
    with open(out_path, "w") as f:
        f.write(str(answer) + "\n")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(input_dir):
        if not name.endswith(".in"):
            continue
        solve_file(
            os.path.join(input_dir, name),
            os.path.join(output_dir, name[:-3] + ".out"),
        )


if __name__ == "__main__":
    main()
