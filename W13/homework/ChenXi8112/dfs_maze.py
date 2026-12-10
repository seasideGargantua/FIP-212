"""W13 研讨课一：迷宫 DFS 找一条通路。"""


def dfs_maze(maze, start, end):
    """从 start 出发找一条到 end 的通路，找到返回 True。"""
    visited = set()

    def dfs(r, c):
        if (r, c) == end:
            return True
        visited.add((r, c))                      # 补全①：进入就标记，防止回头
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:   # 右、下、左、上
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) \
               and maze[nr][nc] != '#' and (nr, nc) not in visited:  # 补全②
                if dfs(nr, nc):
                    return True
        return False

    return dfs(start[0], start[1])


if __name__ == "__main__":
    maze = [
        "S...##",
        ".##..#",
        ".##.##",
        ".....#",
        ".#####",
        "E#####",
    ]
    print("DFS 找到通路:", dfs_maze(maze, (0, 0), (5, 0)))
