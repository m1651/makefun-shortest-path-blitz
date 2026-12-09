"""Shortest-path solver for the Shortest Path Blitz bounty.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Dijkstra (heapq, exact Python ints) once per distinct query source, stopping
as soon as every target of that source is settled. Standard library only.
"""

import os
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    in_path = os.path.join(in_dir, name)
    case_id = name[:-3] if name.endswith(".in") else name
    out_path = os.path.join("/output", case_id + ".out")

    with open(in_path, "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source; within a source, group by target so repeated
    # (source, target) pairs share one answer.
    by_source = {}
    for i in range(q):
        s = next(it)
        t = next(it)
        tgt = by_source.get(s)
        if tgt is None:
            by_source[s] = {t: [i]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q
    dist = [0] * n
    stamp = [0] * n  # stamp[u] == mark  <=>  dist[u] is valid this run
    mark = 0
    push = heappush
    pop = heappop

    for s, targets in by_source.items():
        mark += 1
        remaining = len(targets)
        dist[s] = 0
        stamp[s] = mark
        heap = [(0, s)]
        get_target = targets.get
        while heap and remaining:
            d, u = pop(heap)
            if stamp[u] != mark or d != dist[u]:
                continue
            idxs = get_target(u)
            if idxs is not None:
                for i in idxs:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            au = adj[u]
            for v, w in au:
                nd = d + w
                if stamp[v] != mark or nd < dist[v]:
                    dist[v] = nd
                    stamp[v] = mark
                    push(heap, (nd, v))

    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
