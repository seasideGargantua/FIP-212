"""W13 研讨课一：搜索工作坊（迷宫 DFS / BFS / 连通区域）。"""

from collections import deque

MAZE = [
    "S...##",
    ".##..#",
    ".##.##",
    ".....#",
    ".#####",
    "E#####",
]

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # 右 → 下 → 左 → 上


def in_bounds(maze, r, c):
    return 0 <= r < len(maze) and 0 <= c < len(maze[0])


def dfs_maze(maze, start, end, trace=None):
    visited = set()

    def dfs(r, c):
        visited.add((r, c))                      # 补全①：标记当前格子
        if trace is not None:
            trace.append(("visit", (r, c)))
        if (r, c) == end:
            return True
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if in_bounds(maze, nr, nc) and maze[nr][nc] != '#' \
               and (nr, nc) not in visited:      # 补全②：还缺 (nr,nc) not in visited
                if dfs(nr, nc):
                    return True
        if trace is not None:
            trace.append(("back", (r, c)))
        return False

    return dfs(start[0], start[1])


def bfs_shortest(maze, start, end, dist=None):
    visited = {start}
    queue = deque([(start[0], start[1], 0)])

    while queue:
        r, c, d = queue.popleft()
        if dist is not None:
            dist[(r, c)] = d
        if (r, c) == end:
            return d
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if in_bounds(maze, nr, nc) and maze[nr][nc] != '#' and (nr, nc) not in visited:
                visited.add((nr, nc))            # 补全①：入队即标记
                queue.append((nr, nc, d + 1))    # 补全②：步数 +1
    return -1


def bfs_distances(maze, start):
    """把整个连通块的距离都算完（不提前 return），供手绘图用。"""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if in_bounds(maze, nr, nc) and maze[nr][nc] != '#' and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist


def bfs_path(maze, start, end):
    """变式：BFS 顺带还原最短路径。"""
    visited = {start}
    parent = {}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            path = []
            while (r, c) != start:
                path.append((r, c))
                r, c = parent[(r, c)]
            path.append(start)
            return path[::-1]
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if in_bounds(maze, nr, nc) and maze[nr][nc] != '#' and (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))
    return None


def flood_fill(grid, r, c, visited):
    stack = [(r, c)]
    visited.add((r, c))
    while stack:
        cr, cc = stack.pop()
        for dr, dc in DIRS:
            nr, nc = cr + dr, cc + dc
            if in_bounds(grid, nr, nc) and grid[nr][nc] == 1 and (nr, nc) not in visited:
                visited.add((nr, nc))
                stack.append((nr, nc))


def count_regions(grid):
    visited = set()
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and (r, c) not in visited:   # 补全①
                flood_fill(grid, r, c, visited)
                count += 1                                  # 补全②
    return count


def region_list(grid):
    visited = set()
    regions = []
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and (r, c) not in visited:
                before = set(visited)
                flood_fill(grid, r, c, visited)
                regions.append(sorted(visited - before))
    return regions


def show_maze(maze, overlay=None):
    for r in range(len(maze)):
        cells = []
        for c in range(len(maze[0])):
            if overlay and (r, c) in overlay:
                cells.append(str(overlay[(r, c)]).rjust(2))
            else:
                cells.append(" " + maze[r][c])
        print(" ".join(cells))
    print()


def main():
    start, end = (0, 0), (5, 0)

    print("== 迷宫 ==")
    show_maze(MAZE)

    trace = []
    found = dfs_maze(MAZE, start, end, trace)
    order = [pos for kind, pos in trace if kind == "visit"]
    backs = [pos for kind, pos in trace if kind == "back"]
    number = {pos: i + 1 for i, pos in enumerate(order)}

    print(f"DFS 找到终点：{found}；访问格子数 {len(order)}（含重访前就已标记的不重复计）")
    print("访问序号：")
    show_maze(MAZE, number)
    print("访问顺序：" + " → ".join(f"({r},{c})" for r, c in order))
    print(f"回溯点（{len(backs)} 个）：" + "、".join(f"({r},{c})" for r, c in backs))
    print()

    dist = {}
    d = bfs_shortest(MAZE, start, end, dist)
    print(f"BFS 最短距离：{d} 步")
    full = bfs_distances(MAZE, start)
    print("各可达格到 S 的最短距离（整块算完）：")
    show_maze(MAZE, full)

    path = bfs_path(MAZE, start, end)
    print(f"最短路径（{len(path) - 1} 步）：" + " → ".join(f"({r},{c})" for r, c in path))
    print()

    grid = [
        [1, 1, 1, 0, 1, 1],
        [0, 0, 1, 0, 0, 1],
        [1, 0, 0, 0, 1, 0],
        [1, 1, 0, 1, 1, 0],
        [0, 1, 0, 1, 0, 0],
        [0, 0, 0, 1, 1, 1],
    ]
    regions = region_list(grid)
    print(f"== 连通区域：共 {count_regions(grid)} 片 ==")
    for i, region in enumerate(regions, 1):
        coords = " ".join(f"({r},{c})" for r, c in region)
        print(f"区域 {i}（{len(region)} 格）：{coords}")
    print(f"外层循环触发 flood_fill 的次数：{len(regions)}")

    assert dfs_maze(MAZE, start, end) is True
    assert bfs_shortest(MAZE, start, end) == 5
    assert bfs_path(MAZE, start, end) == [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)]
    assert count_regions(grid) == 4


if __name__ == "__main__":
    main()
