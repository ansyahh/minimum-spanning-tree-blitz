"""Minimum spanning tree solver: exact Kruskal on packed integer edges.

Reads one graph from /input/<id>.in and writes the total weight of its
minimum spanning tree (or -1 when the graph is not connected) to
/output/<id>.out. Python 3.13, standard library only.

Input format: the first line holds n (vertices) and m (edges); each of the
next m lines holds u, v and w, an undirected edge between vertices u and v
(numbered 0 to n - 1) of weight w, with 0 <= w < 2**62. The answer is the
exact MST total, which can pass 2**63, or -1 for a disconnected graph
(a graph of one vertex is connected and its answer is 0).

Speed notes (the contest ranks by CPU time):
- The whole file is tokenised once with bytes.split + map(int, ...).
- Each edge is packed into a single int, (w << 34) | (u << 17) | v.
  Vertices fit in 17 bits (n <= 50000 < 2**17) and weights in 62 bits, so
  the packed int orders edges by weight first, then by endpoints, and a
  list of ints sorts and compares faster than a list of tuples.
- Loops (u == v) can never join a tree, so they are dropped while packing.
- Union-find uses iterative path halving and union by size, with the find
  inlined in the scan loop, and the scan stops as soon as n - 1 tree edges
  are taken.
"""

import os

# The sandbox mounts the case at /input and /output in a container; under the
# local process driver the same mounts arrive as environment variables
# (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), so read the variable first and
# fall back to the container path.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Bit layout of a packed edge: weight in bits 34+, u in bits 17..33, v in
# bits 0..16. Vertices are < 2**17, weights < 2**62, so fields never overlap.
SHIFT_W = 34
SHIFT_U = 17
VERTEX_MASK = (1 << 17) - 1


def mst_total(data):
    """Return the exact MST total of the graph in data, or -1."""
    nums = map(int, data.split())
    n = next(nums)
    next(nums)  # m: the token stream holds exactly 3*m more numbers
    edges = [
        (w << SHIFT_W) | (u << SHIFT_U) | v
        for u, v, w in zip(nums, nums, nums)
        if u != v
    ]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        w = e >> SHIFT_W
        u = (e >> SHIFT_U) & VERTEX_MASK
        v = e & VERTEX_MASK
        # Find u's root, halving the path on the way up.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # Find v's root, halving the path on the way up.
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    name = names[0]
    in_path = os.path.join(INPUT_DIR, name)
    stem = name[:-3] if name.endswith(".in") else name
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")
    with open(in_path, "rb") as f:
        data = f.read()
    # Trivial graphs need no edge scan: one vertex is connected (answer 0),
    # and more vertices with no edges are disconnected (answer -1).
    head = data.split(None, 2)
    n = int(head[0])
    if n == 1:
        answer = 0
    elif int(head[1]) == 0:
        answer = -1
    else:
        answer = mst_total(data)
    with open(out_path, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
