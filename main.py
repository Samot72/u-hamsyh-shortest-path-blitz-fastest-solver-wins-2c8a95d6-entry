import os
from heapq import heappop, heappush

INF = float("inf")


def dijkstra(adj, s, targets, dist, stamp, run):
    """Single-source Dijkstra that stops once every target is settled."""
    dist[s] = 0
    stamp[s] = run
    heap = [(0, s)]
    remaining = len(targets)
    settled = {}
    while heap and remaining:
        d, u = heappop(heap)
        if stamp[u] != run or d != dist[u]:
            continue
        if u in targets:
            settled[u] = d
            remaining -= 1
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if stamp[v] != run or nd < dist[v]:
                stamp[v] = run
                dist[v] = nd
                heappush(heap, (nd, v))
    return settled


def bidirectional(adj, radj, s, t, dist_f, stamp_f, dist_b, stamp_b, run):
    """Bidirectional Dijkstra for a single s->t query.

    Expands whichever frontier currently has the smaller heap top and
    stops when the two frontier minima can no longer beat the best
    complete path found through a meeting edge/vertex. On sparse
    directed graphs this typically settles far fewer vertices than a
    one-directional search.
    """
    dist_f[s] = 0
    stamp_f[s] = run
    dist_b[t] = 0
    stamp_b[t] = run
    heap_f = [(0, s)]
    heap_b = [(0, t)]
    best = INF
    while heap_f and heap_b:
        top_f = heap_f[0][0]
        top_b = heap_b[0][0]
        if top_f + top_b >= best:
            break
        if top_f <= top_b:
            d, u = heappop(heap_f)
            if stamp_f[u] != run or d != dist_f[u]:
                continue
            if stamp_b[u] == run and d + dist_b[u] < best:
                best = d + dist_b[u]
            for v, w in adj[u]:
                nd = d + w
                if stamp_f[v] != run or nd < dist_f[v]:
                    stamp_f[v] = run
                    dist_f[v] = nd
                    heappush(heap_f, (nd, v))
                    if stamp_b[v] == run and nd + dist_b[v] < best:
                        best = nd + dist_b[v]
        else:
            d, u = heappop(heap_b)
            if stamp_b[u] != run or d != dist_b[u]:
                continue
            if stamp_f[u] == run and d + dist_f[u] < best:
                best = d + dist_f[u]
            for v, w in radj[u]:
                nd = d + w
                if stamp_b[v] != run or nd < dist_b[v]:
                    stamp_b[v] = run
                    dist_b[v] = nd
                    heappush(heap_b, (nd, v))
                    if stamp_f[v] == run and nd + dist_f[v] < best:
                        best = nd + dist_f[v]
    return -1 if best == INF else best


def main():
    names = os.listdir("/input")
    with open("/input/" + names[0], "rb") as f:
        data = list(map(int, f.read().split()))
    n, m, q = data[0], data[1], data[2]
    if q == 0:
        os.makedirs("/output", exist_ok=True)
        out = "/output/" + names[0][:-3] + ".out" if names[0].endswith(".in") else "/output/" + names[0] + ".out"
        open(out, "w").close()
        return
    adj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = data[i], data[i + 1], data[i + 2]
        adj[u].append((v, w))
        radj[v].append((u, w))
        i += 3
    queries = []
    by_source = {}
    for qi in range(q):
        s, t = data[i], data[i + 1]
        i += 2
        queries.append((s, t))
        if s == t:
            continue
        by_source.setdefault(s, []).append(qi)

    ans = ["0"] * q
    dist = [0] * n
    stamp = [0] * n
    dist_b = [0] * n
    stamp_b = [0] * n
    run = 0
    for s, qidxs in by_source.items():
        targets = {queries[qi][1] for qi in qidxs}
        run += 1
        if len(targets) == 1:
            t = next(iter(targets))
            d = bidirectional(adj, radj, s, t, dist, stamp, dist_b, stamp_b, run)
            for qi in qidxs:
                ans[qi] = str(d)
        else:
            settled = dijkstra(adj, s, targets, dist, stamp, run)
            for qi in qidxs:
                ans[qi] = str(settled.get(queries[qi][1], -1))

    os.makedirs("/output", exist_ok=True)
    out = "/output/" + names[0][:-3] + ".out" if names[0].endswith(".in") else "/output/" + names[0] + ".out"
    with open(out, "w") as f:
        f.write("\n".join(ans))
        if ans:
            f.write("\n")


if __name__ == "__main__":
    main()
