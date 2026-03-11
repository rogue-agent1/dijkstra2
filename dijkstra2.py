#!/usr/bin/env python3
"""dijkstra2 — Dijkstra's shortest path with priority queue. Zero deps."""
import heapq

def dijkstra(adj, source):
    dist = {source: 0}
    prev = {source: None}
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float('inf')):
            continue
        for v, w in adj.get(u, []):
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, prev

def path_to(prev, target):
    p, cur = [], target
    while cur is not None:
        p.append(cur)
        cur = prev.get(cur)
    return p[::-1] if p and p[-1] != target else p[::-1]

def main():
    adj = {
        'A': [('B',4),('C',2)], 'B': [('D',3),('C',5)],
        'C': [('B',1),('D',8),('E',10)], 'D': [('E',2)], 'E': []
    }
    dist, prev = dijkstra(adj, 'A')
    print("Dijkstra from A:")
    for node in sorted(dist):
        print(f"  {node}: dist={dist[node]}, path={' -> '.join(path_to(prev, node))}")

if __name__ == "__main__":
    main()
