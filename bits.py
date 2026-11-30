def kruskal(nodes, edges):
    uf = UnionFind(nodes)
    mst_edges = []
    total_cost = 0
    # Sort by weight first (preserving input order on ties)
    for u, v, w in sorted(edges, key=lambda item: item[2]):
        if len(mst_edges) == len(nodes) - 1:
            print(f"REJECT {u} - {v} ({w})")
            continue
        if uf.union(u, v):
            mst_edges.append((u, v, w))
            total_cost += w
            print(f"ACCEPT {u} - {v} ({w})")
        else:
            print(f"REJECT {u} - {v} ({w})")
    return mst_edges, total_cost

import heapq

def prim(nodes, edges, start):
    adj = build_adjacency(edges)
    visited = {start}
    mst_edges = []
    total_cost = 0
    heap = [(w, start, nxt) for nxt, w in adj.get(start, [])]
    heapq.heapify(heap)

    while heap and len(mst_edges) < len(nodes) - 1:
        w, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst_edges.append((u, v, w))
        total_cost += w
        print(f"{u} - {v} ({w})")
        for nxt, nw in adj.get(v, []):
            if nxt not in visited:
                heapq.heappush(heap, (nw, v, nxt))

    return mst_edges, total_cost

def dijkstra(nodes, edges, source):
    adj = build_adjacency(edges)
    dist = {source: 0}
    prev = {source: None}
    visited = set()
    heap = [(0, source, None)]

    while heap:
        d, u, parent = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        prev[u] = parent
        for nxt, w in adj.get(u, []):
            if nxt not in visited:
                nd = d + w
                if nd < dist.get(nxt, float("inf")):
                    dist[nxt] = nd
                    heapq.heappush(heap, (nd, nxt, u))

    return dist, prev