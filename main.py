import os
from heapq import heappop, heappush


def main():
    names = os.listdir("/input")
    with open("/input/" + names[0], "rb") as f:
        data = list(map(int, f.read().split()))
    n, m, q = data[0], data[1], data[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[data[i]].append((data[i + 1], data[i + 2]))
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
    run = 0
    for s, qidxs in by_source.items():
        targets = {queries[qi][1] for qi in qidxs}
        run += 1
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
        for qi in qidxs:
            t = queries[qi][1]
            ans[qi] = str(settled.get(t, -1))

    os.makedirs("/output", exist_ok=True)
    out = "/output/" + names[0][:-3] + ".out" if names[0].endswith(".in") else "/output/" + names[0] + ".out"
    with open(out, "w") as f:
        f.write("\n".join(ans))
        if ans:
            f.write("\n")


if __name__ == "__main__":
    main()
