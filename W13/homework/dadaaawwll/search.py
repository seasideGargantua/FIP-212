import sys
from collections import deque


MAZE = (
    "S...##",
    ".##..#",
    ".##.##",
    ".....#",
    ".#####",
    "E#####",
)
START = (0, 0)
END = (5, 0)
DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def _inside(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[r])


def _neighbors(grid, r, c):
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if _inside(grid, nr, nc):
            yield nr, nc


def dfs_maze(maze, start, end):
    if any(not _inside(maze, r, c) or maze[r][c] == "#" for r, c in (start, end)):
        return False
    visited = set()

    def dfs(r, c):
        if (r, c) == end:
            return True
        visited.add((r, c))
        for nr, nc in _neighbors(maze, r, c):
            if maze[nr][nc] != "#" and (nr, nc) not in visited:
                if dfs(nr, nc):
                    return True
        return False

    return dfs(*start)


def _bfs(maze, start, end, parent):
    if any(not _inside(maze, r, c) or maze[r][c] == "#" for r, c in (start, end)):
        return -1
    visited = {start}
    queue = deque([(start, 0)])

    while queue:
        (r, c), steps = queue.popleft()
        if (r, c) == end:
            return steps
        for nr, nc in _neighbors(maze, r, c):
            if maze[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                if parent is not None:
                    parent[(nr, nc)] = (r, c)
                queue.append(((nr, nc), steps + 1))

    return -1


def bfs_shortest(maze, start, end):
    return _bfs(maze, start, end, None)


def bfs_with_path(maze, start, end):
    parent = {start: None}
    steps = _bfs(maze, start, end, parent)
    if steps == -1:
        return -1, []

    path = []
    cell = end
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    path.reverse()
    return steps, path


def flood_fill(grid, r, c, visited):
    visited.add((r, c))
    for nr, nc in _neighbors(grid, r, c):
        if grid[nr][nc] == 1 and (nr, nc) not in visited:
            flood_fill(grid, nr, nc, visited)


def count_regions(grid):
    visited = set()
    count = 0
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == 1 and (r, c) not in visited:
                flood_fill(grid, r, c, visited)
                count += 1
    return count


def word_exists(board, word):
    if not word:
        return True
    visited = set()

    def dfs(r, c, i):
        if (r, c) in visited or board[r][c] != word[i]:
            return False
        if i == len(word) - 1:
            return True
        visited.add((r, c))
        for nr, nc in _neighbors(board, r, c):
            if dfs(nr, nc, i + 1):
                return True
        visited.remove((r, c))
        return False

    for r, row in enumerate(board):
        for c in range(len(row)):
            if dfs(r, c, 0):
                return True
    return False


def main(args):
    if args == ["dfs"]:
        print(f"DFS reachable: {dfs_maze(MAZE, START, END)}")
        return 0
    if args == ["bfs"]:
        print(f"BFS shortest steps: {bfs_shortest(MAZE, START, END)}")
        return 0
    print("Usage: python search.py {dfs|bfs}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
