# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewikagura/minimum-spanning-tree-blitz-fastest-solver/competition.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewikagura/minimum-spanning-tree-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewikagura/minimum-spanning-tree-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight for graphs up to 50,000 vertices
and 100,000 edges with weights up to 2^62 - 1, in pure Python 3.13
(standard library only). Reads `/input/<id>.in`, writes `/output/<id>.out`:
the exact MST total, or `-1` when the graph is not connected.

## Approach — packed-int Kruskal

- One binary read, `map(int, data.split())` parse at C speed; a header peek
  exits early for the one-vertex (answer 0) and too-few-edges (answer -1)
  cases.
- Each non-loop edge is packed into a single integer key
  `(w << 32) | (u << 16) | v`, so the edge sort is Timsort over plain ints
  in C — no tuple comparisons.
- Union-find over flat lists: iterative path halving inlined, union by
  size, a same-parent quick reject that skips both finds for most
  non-tree edges, and early exit the moment n-1 edges are accepted.
- Exact integer arithmetic throughout: weights near 2^62 and answers past
  2^63 stay exact (never floats). Loops never join the tree, repeated
  edges keep their lightest copy by sort order, weight-0 edges are kept,
  and disconnectedness is decided by accepted-edge count, not edge count.

Verified against all 7 public examples from the contest kit and 300
generated differential cases (dense, few-distinct-weights, long chain,
star, disconnected by one vertex, loops + repeated edges at 2^53-2^54,
zeros and giants, two components) against a plain reference Kruskal —
0 mismatches, byte-identical across runs.
