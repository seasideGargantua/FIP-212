"""W13 研讨课一（可选）：BFS 还原最短路径。"""

from collections import deque


def bfs_path(maze, start, end):
    """用 parent 字典还原最短路径，不可达返回 []。"""
    parent = {start: None}  # 取代 visited 集合，并记录每步的上一步位置
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            break
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:   # 右、下、左、上
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) \
               and maze[nr][nc] != '#' and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)        # 入队时记录来源
                queue.append((nr, nc))
    if end not in parent:   # 没路
        return []
    path, node = [], end
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path


if __name__ == "__main__":
    maze = [
        "S...##",
        ".##..#",
        ".##.##",
        ".....#",
        ".#####",
        "E#####",
    ]
    print("BFS 最短路径:", bfs_path(maze, (0, 0), (5, 0)))
