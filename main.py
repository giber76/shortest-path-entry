"""Shortest Path Blitz - fastest single-source shortest path solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Standard input/output are not used.

Strategy (built for speed on the hidden tests):
  * One fast parse of the whole file: bytes.split() + map(int, ...).
  * Adjacency as lists of (neighbour, weight) tuples.
  * Queries grouped by source; one Dijkstra per distinct source, with
    results cached per (source, target) pair, so repeated pairs cost nothing.
  * Each Dijkstra stops as soon as every target asked from that source is
    settled -- never searches past the last target.
  * Distance array allocated once and reset only over touched nodes, so a
    test with hundreds of sources never pays a fresh O(N) list per source.
  * Exact Python ints throughout (answers can pass 2**53).
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    # The grader mounts the case at /input and collects /output; it also
    # exports both paths (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), which
    # under a local process-driver run point at host temp dirs instead of
    # /input and /output -- honour the variables when they are set.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    # The only file in /input; its stem is the case id.
    name = None
    for n in names:
        if n.endswith(".in"):
            name = n
            break
    if name is None:
        name = sorted(names)[0]
    case_id = name[:-3] if name.endswith(".in") else name

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    # Answers default to -1 (unreachable); filled in below.
    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for qi in range(q):
            s = next(it)
            t = next(it)
            if s == t:
                ans[qi] = 0
    else:
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it)
            v = next(it)
            w = next(it)
            adj[u].append((v, w))

        # Group queries by source, then by target (dedupe repeated pairs).
        by_src = {}
        for qi in range(q):
            s = next(it)
            t = next(it)
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

        dist = [INF] * n
        for src, tmap in by_src.items():
            # s == t answers 0 without any search.
            self_q = tmap.pop(src, None)
            if self_q is not None:
                for qi in self_q:
                    ans[qi] = 0
            if not tmap:
                continue
            if not adj[src]:
                continue  # nothing reachable from this source

            touched = [src]
            dist[src] = 0
            heap = [(0, src)]
            remaining = len(tmap)
            push = heappush
            pop = heappop
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                hit = tmap.get(u)
                if hit is not None:
                    for qi in hit:
                        ans[qi] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                du = d
                for v, w in adj[u]:
                    nd = du + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))
            for u in touched:
                dist[u] = INF

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
