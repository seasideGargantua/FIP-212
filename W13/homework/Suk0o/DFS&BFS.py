# DFS
def dfs_maze(maze, start, end):
    visited = set()

    def dfs(r, c):
        if (r, c) == end:
            return True
        visited.add((r, c))
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) \
               and maze[nr][nc] != '#' and (nr, nc) not in visited:
                if dfs(nr, nc):
                    return True
        return False

    return dfs(start[0], start[1])
# Flood Fill Algorithm
def flood_fill(grid, r, c, visited):    
    if (r, c) in visited or grid[r][c] == 0:
        return
    visited.add((r, c))
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            flood_fill(grid, nr, nc, visited)
# Count Regions in a Grid
def count_regions(grid):
    visited = set()
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and (r, c) not in visited:
                flood_fill(grid, r, c, visited)
                count += 1
    return count
# BFS
from collections import deque
def bfs_shortest_path(maze, start, end):
    queue = deque([(start[0], start[1],0)])  # (row, col, distance)
    visited = set([start])
    while queue:
        r, c, d = queue.popleft()
        if (r, c) == end:
            return d  # Return the distance to the end
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and (nr, nc) not in visited:
                if maze[nr][nc] != '#':
                    visited.add((nr, nc))
                    queue.append((nr, nc, d + 1))
# BFS_revert
def bfs_revert(maze, start, end):
    queue = deque([start])
    visited = set([start])
    parent = {start: None}

    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            path = []
            while (r, c) is not None:
                path.append((r, c))
                r, c = parent[(r, c)]
            return path[::-1]  # Return reversed path
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) and (nr, nc) not in visited:
                if maze[nr][nc] != '#':
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    queue.append((nr, nc))
# solve_n_queens
def solve_n_queens(n):
    def valid(row, col):
        for prev_row in range(row):
            if (cols[prev_row] == col or
                abs(cols[prev_row] - col) == abs(prev_row - row)):
                return False
        return True

    def place_queen(row):
        if row == n:
            result.append(cols[:])
            return
        for col in range(n):
            if valid(row, col):
                cols[row] = col
                place_queen(row + 1)

    result = []
    cols = [-1] * n
    place_queen(0)
    return result
# solve_sudoku
def solve_sudoku(board):
    def is_valid(row, col, digit):
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3

        for i in range(9):
            if board[row][i] == digit or board[i][col] == digit:
                return False

        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if board[r][c] == digit:
                    return False

        return True

    empty_cell = None
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                empty_cell = (row, col)
                break
        if empty_cell is not None:
            break

    if empty_cell is None:
        return True

    row, col = empty_cell
    for digit in range(1, 10):
        if is_valid(row, col, digit):
            board[row][col] = digit  # Choose
            if solve_sudoku(board):  # Recurse
                return True
            board[row][col] = 0  # Undo

    return False
print(solve_n_queens(8)[0])
puzzle = [
    [5,3,0, 0,7,0, 0,0,0],
    [6,0,0, 1,9,5, 0,0,0],
    [0,9,8, 0,0,0, 0,6,0],

    [8,0,0, 0,6,0, 0,0,3],
    [4,0,0, 8,0,3, 0,0,1],
    [7,0,0, 0,2,0, 0,0,6],

    [0,6,0, 0,0,0, 2,8,0],
    [0,0,0, 4,1,9, 0,0,5],
    [0,0,0, 0,8,0, 0,7,9],
]
import copy
givens = copy.deepcopy(puzzle)
assert solve_sudoku(puzzle) == True

# 验证 1：每行/列/宫都是 1-9 无重复
def check_solution(b):
    for i in range(9):
        if sorted(b[i]) != list(range(1, 10)): return False
        if sorted(b[r][i] for r in range(9)) != list(range(1, 10)): return False
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = [b[br+di][bc+dj] for di in range(3) for dj in range(3)]
            if sorted(box) != list(range(1, 10)): return False
    return True

print("Solution valid?", check_solution(puzzle))

# 验证 2：原题给定的数字一个都不许改
ok = all(givens[r][c] == 0 or givens[r][c] == puzzle[r][c]
         for r in range(9) for c in range(9))
print("Givens untouched?", ok)