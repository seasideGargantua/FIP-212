"""W13 研讨课二项目 B：数独求解器（回溯：做选择 / 递归 / 撤销）。"""


def find_empty(board):
    """按行优先找第一个空格，返回 (r, c)；没有空格返回 None。"""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def is_valid(board, row, col, digit):
    """digit 放进 (row, col) 是否不违反行、列和 3×3 宫约束。"""
    # 行、列不重复
    for i in range(9):
        if board[row][i] == digit or board[i][col] == digit:
            return False
    br, bc = row // 3 * 3, col // 3 * 3  # 3×3 宫的左上角
    # 3×3 宫不重复
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == digit:
                return False
    return True


def solve_sudoku(board):
    """原地求解 9×9 数独（0 表示空格），有解返回 True。"""
    empty = find_empty(board)
    if empty is None:
        return True
    row, col = empty
    for digit in range(1, 10):
        if is_valid(board, row, col, digit):
            board[row][col] = digit              # 做选择
            if solve_sudoku(board):              # 递归
                return True
            board[row][col] = 0                  # 没成功，撤销
    return False


def check_solution(board):
    """验证每行、每列、每个 3×3 宫都是 1–9 无重复。"""
    for i in range(9):
        if sorted(board[i]) != list(range(1, 10)):
            return False
        if sorted(board[r][i] for r in range(9)) != list(range(1, 10)):
            return False
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = [board[br + di][bc + dj] for di in range(3) for dj in range(3)]
            if sorted(box) != list(range(1, 10)):
                return False
    return True


if __name__ == "__main__":
    import copy

    puzzle = [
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
    givens = copy.deepcopy(puzzle)

    solved = solve_sudoku(puzzle)
    print("solve_sudoku 返回:", solved)
    print("求解结果:")
    for row in puzzle:
        print(" ".join(str(x) for x in row))

    print("Solution valid?", check_solution(puzzle))
    ok = all(givens[r][c] == 0 or givens[r][c] == puzzle[r][c]
             for r in range(9) for c in range(9))
    print("Givens untouched?", ok)
