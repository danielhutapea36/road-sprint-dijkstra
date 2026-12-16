#!/usr/bin/env python3
"""Road Sprint Dijkstra -- multi-source shortest paths over road networks.

Reads T weighted directed maps and, for each map, prints the number of
nodes reachable from the nearest of S dispatch hubs and the sum of those
shortest distances.

Input layout (per map): a line 'N M S', a line of S hub indices, then M
lines 'u v w' (non-negative weights). Hubs are distance 0 and count as
reachable.

I/O contract: the make.fun graders place the test case at /input/<id>.in
and read the answers from /output/<id>.out; when no /input case is
present the program reads stdin and writes stdout instead, so the
public sample check (python3 main.py < sample.txt) works unchanged.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve_maps(nums):
    """Parse the flat int list and solve every map.

    Returns a list of '<reachable> <distance_sum>' answer lines.

    Speed notes: edges are laid out once per map with a counting sort
    into flat neighbour/weight arrays (no per-edge tuples, no nested
    lists), and heap entries are packed into a single int
    (distance << 13 | node, valid because N <= 5000 < 8192), so the
    heap holds plain ints instead of tuples.
    """
    p = 0
    t = nums[p]
    p += 1
    out = []
    for _ in range(t):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        # Counting sort of the m edges by start node into flat arrays.
        cnt = [0] * (n + 1)
        edges = nums[p:p + 3 * m]
        p += 3 * m
        for i in range(0, 3 * m, 3):
            cnt[edges[i] + 1] += 1
        start = cnt
        for i in range(n):
            start[i + 1] += start[i]
        to_v = [0] * m
        to_w = [0] * m
        pos = start[:]
        for i in range(0, 3 * m, 3):
            u = edges[i]
            j = pos[u]
            pos[u] = j + 1
            to_v[j] = edges[i + 1]
            to_w[j] = edges[i + 2]
        dist = [INF] * n
        heap = []
        push = heappush
        for h in hubs:
            dist[h] = 0
            push(heap, h)  # distance 0 packs to just the node index
        pop = heappop
        while heap:
            e = pop(heap)
            d = e >> 13
            u = e & 8191
            if d != dist[u]:
                continue
            nd_base = d
            for j in range(start[u], start[u + 1]):
                v = to_v[j]
                nd = nd_base + to_w[j]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        reachable = 0
        total = 0
        for d in dist:
            if d != INF:
                reachable += 1
                total += d
        out.append(f"{reachable} {total}")
    return out


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = "/input/" + name
            out_path = "/output/" + name[:-3] + ".out"
            break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        answers = solve_maps(list(map(int, data.split())))
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(answers))
            if answers:
                f.write("\n")
    else:
        data = sys.stdin.buffer.read()
        if not data:
            return
        answers = solve_maps(list(map(int, data.split())))
        sys.stdout.write("\n".join(answers))
        if answers:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
