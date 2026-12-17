"""W14 研讨课一任务 2：好友网 BFS 传播（入队即标记 visited）。"""

from collections import deque


def bfs(graph, start):
    """从 start 出发做 BFS，返回 [(顶点, 手数), ...]；入队即标记 visited。"""
    visited = {start}
    queue = deque([(start, 0)])
    order = []
    while queue:
        u, d = queue.popleft()
        order.append((u, d))
        for v in graph[u]:
            if v not in visited:          # 补全①：未访问才入队
                visited.add(v)            # 补全②：入队即标记，避免重复入队
                queue.append((v, d + 1))
    return order


if __name__ == "__main__":
    # 8 顶点、11 条边的无向好友网（邻接表双向存储）
    friends = {
        "A": {"B", "C", "E"},
        "B": {"A", "D", "F"},
        "C": {"A", "D", "G"},
        "D": {"B", "C", "H"},
        "E": {"A", "F"},
        "F": {"B", "E", "H"},
        "G": {"C", "H"},
        "H": {"D", "F", "G"},
    }
    order = bfs(friends, "A")
    hands = {}
    for node, d in order:
        hands.setdefault(d, set()).add(node)
    print("BFS 各手:", hands)
    assert hands == {
        0: {"A"},
        1: {"B", "C", "E"},
        2: {"D", "F", "G"},
        3: {"H"},
    }

    print("全部断言通过")
