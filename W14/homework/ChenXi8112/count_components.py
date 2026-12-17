"""W14 研讨课一任务 3：连通分量计数（孤立顶点也自成一个分量）。"""


def flood_fill(graph, start, visited):
    """从 start 出发递归漫延整个连通分量，把顶点全部加入 visited。"""
    visited.add(start)
    for node in graph[start]:
        if node not in visited:
            flood_fill(graph, node, visited)


def count_components(graph):
    """统计连通分量数；孤立顶点（无邻居）也自成一个分量。"""
    visited = set()
    count = 0
    for node in graph:
        if node not in visited:
            count += 1
            flood_fill(graph, node, visited)
    return count


if __name__ == "__main__":
    # 保留孤立顶点 K
    network = {
        "A": {"B", "C"},
        "B": {"A", "C", "D"},
        "C": {"A", "B"},
        "D": {"B"},
        "E": {"F", "G"},
        "F": {"E"},
        "G": {"E", "H"},
        "H": {"G"},
        "I": {"J"},
        "J": {"I"},
        "K": set(),
    }
    print("连通分量数:", count_components(network))
    assert count_components(network) == 4

    print("全部断言通过")
