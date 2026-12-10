"""W13 研讨课二·项目 B：数独求解器（Vibe Coding 产物 + 验证）。"""

import copy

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


def valid(board, r, c, x):
    """约束检查（剪枝）：同一行、同一列、同一 3×3 宫都不能已有 x。"""
    for k in range(9):
        if board[r][k] == x or board[k][c] == x:
            return False
    br, bc = r - r % 3, c - c % 3
    for i in range(3):
        for j in range(3):
            if board[br + i][bc + j] == x:
                return False
    return True


def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def solve_sudoku(board, stats=None):
    """回溯求解，原地修改 board；找到解返回 True。"""
    spot = find_empty(board)
    if spot is None:              # Base Case：没有空格 = 已解完
        return True
    r, c = spot
    for x in range(1, 10):
        if not valid(board, r, c, x):
            continue
        board[r][c] = x           # 做选择
        if stats is not None:
            stats["tries"] += 1
        if solve_sudoku(board, stats):   # 递归
            return True
        board[r][c] = 0           # 撤销
        if stats is not None:
            stats["undos"] += 1
    return False


def solve_sudoku_no_undo(board):
    """故意漏掉「撤销」那一行：用来验证撤销为什么不能省。"""
    spot = find_empty(board)
    if spot is None:
        return True
    r, c = spot
    for x in range(1, 10):
        if not valid(board, r, c, x):
            continue
        board[r][c] = x
        if solve_sudoku_no_undo(board):
            return True
        # 这里本该 board[r][c] = 0
    return False


def check_solution(b):
    for i in range(9):
        if sorted(b[i]) != list(range(1, 10)):
            return False
        if sorted(b[r][i] for r in range(9)) != list(range(1, 10)):
            return False
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = [b[br + di][bc + dj] for di in range(3) for dj in range(3)]
            if sorted(box) != list(range(1, 10)):
                return False
    return True


def show(board):
    for r in range(9):
        if r and r % 3 == 0:
            print("------+-------+------")
        row = []
        for c in range(9):
            if c and c % 3 == 0:
                row.append("|")
            row.append(str(board[r][c]) if board[r][c] else ".")
        print(" ".join(row))
    print()


def main():
    puzzle = copy.deepcopy(PUZZLE)
    givens = copy.deepcopy(puzzle)

    print("==== 原题 ====")
    show(puzzle)

    stats = {"tries": 0, "undos": 0}
    solved = solve_sudoku(puzzle, stats)
    print(f"solve_sudoku(board) 返回：{solved}")
    print(f"尝试放置次数：{stats['tries']}；撤销次数：{stats['undos']}")
    show(puzzle)

    print(f"验证 1 每行/列/宫均为 1-9 无重复：{check_solution(puzzle)}")
    ok = all(givens[r][c] == 0 or givens[r][c] == puzzle[r][c]
             for r in range(9) for c in range(9))
    print(f"验证 2 原题给定数字未被修改：{ok}")

    bad = copy.deepcopy(PUZZLE)
    res = solve_sudoku_no_undo(bad)
    print(f"验证 3 去掉「撤销」那一行：返回 {res}，盘面合法？{check_solution(bad)}，"
          f"原题数字被改？{not all(givens[r][c] == 0 or givens[r][c] == bad[r][c] for r in range(9) for c in range(9))}")

    assert solved is True
    assert check_solution(puzzle)
    assert ok


if __name__ == "__main__":
    main()
