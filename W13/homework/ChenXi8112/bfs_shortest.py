"""W13 研讨课一：迷宫 BFS 最短步数。"""

from collections import deque


def bfs_shortest(maze, start, end):
    """返回 start 到 end 的最短步数，不可达返回 -1。"""
    queue = deque([(start[0], start[1], 0)])
    visited = {start}
    while queue:
        r, c, step = queue.popleft()
        if (r, c) == end:
            return step
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:   # 右、下、左、上
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) \
               and maze[nr][nc] != '#' and (nr, nc) not in visited:
                visited.add((nr, nc))            # 补全①：入队即标记
                queue.append((nr, nc, step + 1))  # 补全②：步数 +1
    return -1


if __name__ == "__main__":
    maze = [
        "S...##",
        ".##..#",
        ".##.##",
        ".....#",
        ".#####",
        "E#####",
    ]
    print("BFS 最短步数:", bfs_shortest(maze, (0, 0), (5, 0)))
