"""W14 研讨课二项目 A：Prim 最小生成树（懒删除）。"""

import heapq


def prim(graph, start):
    """返回 (mst, total)：mst 为 [(u, v, w), ...]，不连通时返回 ([], -1)。"""
    mst = []
    total = 0
    visited = set()
    heap = [(0, start, None)]       # (边权, 顶点, 来源顶点)
    while heap:
        w, v, u = heapq.heappop(heap)
        if v in visited:            # 懒删除：另一端已入网，这是过时堆条目
            continue
        visited.add(v)
        if u is not None:
            mst.append((u, v, w))
            total += w
        for nxt, nw in graph[v].items():
            if nxt not in visited:
                heapq.heappush(heap, (nw, nxt, v))

    if len(visited) != len(graph):  # 图不连通，无法生成 MST
        return [], -1
    return mst, total


if __name__ == "__main__":
    graph = {
        "A": {"B": 4, "C": 2, "D": 6},
        "B": {"A": 4, "C": 3, "E": 5},
        "C": {"A": 2, "B": 3, "D": 1, "F": 8},
        "D": {"A": 6, "C": 1, "E": 4, "F": 7},
        "E": {"B": 5, "D": 4, "F": 6},
        "F": {"C": 8, "D": 7, "E": 6},
    }
    mst, total = prim(graph, "A")
    print("mst:", mst)
    print("total:", total)
    assert total == 16, "最小总缆长应为 16"
    assert mst == [
        ("A", "C", 2),
        ("C", "D", 1),
        ("C", "B", 3),
        ("D", "E", 4),
        ("E", "F", 6),
    ]

    # 不连通图应判定失败
    graph2 = {
        "A": {"B": 1},
        "B": {"A": 1},
        "C": {},
    }
    assert prim(graph2, "A") == ([], -1)

    print("全部断言通过")
