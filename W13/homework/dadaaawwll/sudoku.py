PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def solve_sudoku(board):
    def is_safe(r, c, num):
        for j in range(9):
            if j != c and board[r][j] == num:
                return False
            if j != r and board[j][c] == num:
                return False
        row0 = r // 3 * 3
        col0 = c // 3 * 3
        for rr in range(row0, row0 + 3):
            for cc in range(col0, col0 + 3):
                if (rr, cc) != (r, c) and board[rr][cc] == num:
                    return False
        return True

    empty = []
    for r in range(9):
        for c in range(9):
            num = board[r][c]
            if num == 0:
                empty.append((r, c))
            elif not 1 <= num <= 9 or not is_safe(r, c, num):
                return False

    def dfs(i):
        if i == len(empty):
            return True
        r, c = empty[i]
        for num in range(1, 10):
            if not is_safe(r, c, num):
                continue
            board[r][c] = num
            if dfs(i + 1):
                return True
            board[r][c] = 0
        return False

    return dfs(0)


if __name__ == "__main__":
    board = [row[:] for row in PUZZLE]
    solved = solve_sudoku(board)
    print(solved)
    if solved:
        for row in board:
            print(*row)
