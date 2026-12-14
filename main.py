#!/usr/bin/env python3
# Minimum Spanning Tree Blitz: exact MST total weight, fastest solver.
# Packed-int Kruskal: each edge becomes one integer key (w<<32)|(u<<16)|v,
# sorted in C by Timsort; iterative path-halving union-find with union by
# size and early exit at n-1 accepted edges. Exact integer arithmetic
# throughout (weights up to 2^62-1, answers past 2^63).
import os
import sys


def main():
    names = os.listdir("/input") if os.path.isdir("/input") else []
    if names:
        name = names[0]
        in_path = "/input/" + name
        out_path = "/output/" + (name[:-3] if name.endswith(".in") else name) + ".out"
    else:  # local testing only; the grader always provides /input
        in_path, out_path = sys.argv[1], sys.argv[2]

    with open(in_path, "rb") as fh:
        data = fh.read()

    head = data.split(None, 2)
    n = int(head[0])
    m = int(head[1]) if len(head) > 1 else 0
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        it = iter(map(int, data.split()))
        next(it)
        next(it)
        # Pack (w, u, v) into one sortable int; loops can never join a tree.
        keys = [(w << 32) | (u << 16) | v
                for u, v, w in zip(it, it, it) if u != v]
        keys.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        accepted = 0
        need = n - 1
        for key in keys:
            u = (key >> 16) & 65535
            v = key & 65535
            # Same parent pointer => same component; skip both finds.
            if parent[u] == parent[v]:
                continue
            # find(u) with path halving
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # find(v) with path halving
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += key >> 32
                accepted += 1
                if accepted == need:
                    break
        answer = total if accepted == need else -1

    with open(out_path, "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
