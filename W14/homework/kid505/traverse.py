# traverse.py
from collections import deque

def build_directed_adj(edges):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, set())
        adj[u].add(v)
        adj.setdefault(v, set())
    return adj

def bfs_spread(graph, start):
    visited = set()
    q = deque([start])
    visited.add(start)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for nxt in graph[u]:
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)
    return order

def count_components(graph):
    visited = set()
    cnt = 0
    all_nodes = list(graph.keys())
    for node in all_nodes:
        if node not in visited:
            cnt += 1
            q = deque([node])
            visited.add(node)
            while q:
                u = q.popleft()
                for v in graph[u]:
                    if v not in visited:
                        visited.add(v)
                        q.append(v)
    return cnt

def second_degree(graph, start):
    first = set(graph[start])
    second = set()
    for f in first:
        second.update(graph[f])
    second.discard(start)
    second -= first
    return sorted(second)

if __name__ == "__main__":
    friend_edges = [("A","B"),("B","C"),("A","C")]
    g = build_directed_adj(friend_edges)
    print("BFS传播顺序：", bfs_spread(g, "A"))
    print("连通分量数量：", count_components(g))
    print("二度人脉：", second_degree(g, "A"))
