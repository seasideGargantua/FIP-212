# prim.py
import heapq

def prim(graph, start):
    mst = []
    in_mst = set()
    heap = []
    heapq.heappush(heap, (0, start, None))
    total = 0
    while heap:
        w, v, u = heapq.heappop(heap)
        if v in in_mst:
            continue
        in_mst.add(v)
        if u is not None:
            mst.append((u, v, w))
            total += w
        for nxt, weight in graph[v].items():
            if nxt not in in_mst:
                heapq.heappush(heap, (weight, nxt, v))
    return mst, total

if __name__ == "__main__":
    building_graph = {
        "A": {"B": 2, "C": 5},
        "B": {"A": 2, "D": 3},
        "C": {"A": 5, "D": 1},
        "D": {"B": 3, "C": 1}
    }
    tree, sum_w = prim(building_graph, "A")
    print("Prim 选中边：", tree)
    print("累计长度：", sum_w)
