#!/usr/bin/env python3
"""Dijkstra — shortest path with min-heap priority queue."""
import sys, heapq, collections
def dijkstra(graph, start):
    dist = {start: 0}; prev = {}; pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")): continue
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd; prev[v] = u; heapq.heappush(pq, (nd, v))
    return dist, prev
def path(prev, start, end):
    p = []; n = end
    while n != start and n in prev: p.append(n); n = prev[n]
    p.append(start); return list(reversed(p))
def cli():
    graph = {"A":[("B",4),("C",2)],"B":[("D",3),("C",1)],"C":[("B",1),("D",5)],"D":[("E",1)],"E":[]}
    start = sys.argv[1] if len(sys.argv)>1 else "A"
    dist, prev = dijkstra(graph, start)
    print(f"  From {start}:")
    for node in sorted(dist): p = path(prev, start, node); print(f"    → {node}: dist={dist[node]} path={p}")
if __name__ == "__main__": cli()
