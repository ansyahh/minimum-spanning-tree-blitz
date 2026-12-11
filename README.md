[![Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ansyahh/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ansyahh/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz

Exact MST solver for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, standard library only) reads one graph from `/input/<id>.in` and writes the exact total weight of its minimum spanning tree — or `-1` when the graph is not connected — to `/output/<id>.out`.

Speed comes from packing each edge into a single int `(w << 34) | (u << 17) | v` so the sort compares plain ints, dropping loops while packing, and running Kruskal with an inlined union-find (iterative path halving, union by size) that stops as soon as `n - 1` tree edges are taken.
