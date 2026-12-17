"""W13 研讨课一（可选）：flood fill 数连通区域。"""

from collections import deque


def flood_fill(grid, r, c, visited):
    """从 (r, c) 出发漫延整片陆地，把格子全部加入 visited。"""
    queue = deque([(r, c)])
    visited.add((r, c))
    while queue:
        x, y = queue.popleft()
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:   # 右、下、左、上
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) \
               and grid[nx][ny] == 1 and (nx, ny) not in visited:
                queue.append((nx, ny))
                visited.add((nx, ny))


def count_regions(grid):
    """统计上下左右连通的陆地片数。"""
    visited = set()
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and (r, c) not in visited:   # 补全①
                flood_fill(grid, r, c, visited)
                count += 1                                   # 补全②
    return count


if __name__ == "__main__":
    grid = [
        [1, 1, 1, 0, 1, 1],
        [0, 0, 1, 0, 0, 1],
        [1, 0, 0, 0, 1, 0],
        [1, 1, 0, 1, 1, 0],
        [0, 1, 0, 1, 0, 0],
        [0, 0, 0, 1, 1, 1],
    ]
    print("连通区域数:", count_regions(grid))
