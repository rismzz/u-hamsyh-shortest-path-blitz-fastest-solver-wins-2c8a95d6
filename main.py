#!/usr/bin/env python3
"""Shortest Path Blitz — exact Dijkstra solver (stdlib only).

Reads one case from $MAKEFUN_INPUT_DIR/<id>.in (default /input) and writes
answers to $MAKEFUN_OUTPUT_DIR/<id>.out. Falls back to stdin/stdout when no
input directory is present (local testing only).

Strategy: group queries by source, run Dijkstra once per distinct source,
stop as soon as every target of that source is settled, keep only the
lightest of parallel edges, exact Python integers throughout.
"""

import os
import sys
from heapq import heappush, heappop


def read_case():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as f:
                return f.read(), name[:-3]
    return sys.stdin.buffer.read(), None


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    idx = 3

    # Keep only the lightest parallel edge per (u, v).
    best = {}
    for _ in range(m):
        u = nums[idx]; v = nums[idx + 1]; w = nums[idx + 2]
        idx += 3
        key = u * n + v
        old = best.get(key)
        if old is None or w < old:
            best[key] = w

    # Adjacency in CSR form: flat `to` / `wt` arrays with `start` offsets.
    # Faster to iterate than lists of tuples in the Dijkstra hot loop.
    deg = [0] * n
    for key in best:
        deg[key // n] += 1
    start = [0] * (n + 1)
    acc = 0
    for i in range(n):
        start[i] = acc
        acc += deg[i]
    start[n] = acc
    total = acc
    to = [0] * total
    wt = [0] * total
    pos = start[:]
    for key, w in best.items():
        u, v = divmod(key, n)
        p = pos[u]
        pos[u] = p + 1
        to[p] = v
        wt[p] = w

    # Group queries by source, then by target.
    by_source = {}
    queries = []
    for qi in range(q):
        s = nums[idx]; t = nums[idx + 1]
        idx += 2
        queries.append((s, t))
        per_src = by_source.get(s)
        if per_src is None:
            by_source[s] = {t: [qi]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [qi]
            else:
                lst.append(qi)

    answers = [-1] * q
    # Stamped distance arrays: allocated once, reused for every source
    # (no fresh N-sized list or dict per source — matters when a case has
    # hundreds of sources over small graphs).
    dist = [0] * n
    seen = [0] * n
    gen = 0
    # Local bindings for the hot loop.
    to_l = to
    wt_l = wt
    start_l = start
    dist_l = dist
    seen_l = seen

    for s, targets in by_source.items():
        # Dijkstra from s; stop once every target of s is settled.
        gen += 1
        dist_l[s] = 0
        seen_l[s] = gen
        heap = [(0, s)]
        remaining = len(targets)
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if seen_l[u] != gen or dist_l[u] != d:
                continue
            lst = targets.get(u)
            if lst is not None:
                for qi in lst:
                    answers[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for p in range(start_l[u], start_l[u + 1]):
                v = to_l[p]
                nd = d + wt_l[p]
                if seen_l[v] != gen:
                    seen_l[v] = gen
                    dist_l[v] = nd
                    push(heap, (nd, v))
                elif nd < dist_l[v]:
                    dist_l[v] = nd
                    push(heap, (nd, v))

    out = "\n".join(str(a) for a in answers)
    return (out + "\n").encode() if q else b""


def main():
    data, case_id = read_case()
    result = solve(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if case_id is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()
