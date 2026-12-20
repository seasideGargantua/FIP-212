# dijkstra.py
import heapq

def dijkstra(graph, s):
    dist = {v: float('inf') for v in graph}
    parent = {v: None for v in graph}
    dist[s] = 0
    heap = []
    heapq.heappush(heap, (0, s))

    while heap:
        d_u, u = heapq.heappop(heap)
        if d_u > dist[u]:
            continue
        for v, w in graph[u].items():
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, parent

def reconstruct_path(parent, target):
    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]

def triangle_check(dist, graph):
    ok = True
    for u in graph:
        for v, w in graph[u].items():
            if dist[v] > dist[u] + w + 1e-9:
                ok = False
    return ok

if __name__ == "__main__":
    net = {
        "S": {"A": 4, "B": 1},
        "A": {"T": 1},
        "B": {"A": 2, "T": 5},
        "T": {}
    }
    dist_res, par = dijkstra(net, "S")
    print("距离：", dist_res)
    print("到 T 的路径：", reconstruct_path(par, "T"))
    print("三角检验是否满足：", triangle_check(dist_res, net))
