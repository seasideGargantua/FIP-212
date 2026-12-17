"""W14 研讨课二项目 B：Dijkstra 最短路径（懒删除 + 松弛）。"""

import heapq


def dijkstra(graph, start):
    """返回 (dist, parent)；graph 为 {u: {v: w}}，边权非负。"""
    dist = {u: float("inf") for u in graph}
    parent = {u: None for u in graph}
    dist[start] = 0
    heap = [(0, start)]
    done = set()
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:               # 懒删除：跳过已出堆锁定的过时条目
            continue
        done.add(u)
        for v, w in graph[u].items():
            if d + w < dist[v]:     # 松弛：经过 u 到 v 更近
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, parent


if __name__ == "__main__":
    graph = {
        "S": {"A": 2, "B": 6},
        "A": {"S": 2, "B": 3, "C": 4, "D": 9},
        "B": {"S": 6, "A": 3, "C": 1, "E": 7},
        "C": {"A": 4, "B": 1, "D": 2, "E": 5},
        "D": {"A": 9, "C": 2, "T": 3},
        "E": {"B": 7, "C": 5, "T": 2},
        "T": {"D": 3, "E": 2},
    }
    dist, parent = dijkstra(graph, "S")
    print("dist:", dist)
    print("dist['T']:", dist["T"])
    assert dist == {
        "S": 0,
        "A": 2,
        "B": 5,
        "C": 6,
        "D": 8,
        "E": 11,
        "T": 11,
    }

    # 验证 1：parent 链走回起点
    path, cur = [], "T"
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path = path[::-1]
    print("path:", path)
    assert path == ["S", "A", "C", "D", "T"]

    # 验证 2：最优性三角检验
    ok = all(dist[v] <= dist[u] + w
             for u in graph for v, w in graph[u].items())
    print("Optimal?", ok)
    assert ok

    print("全部断言通过")
