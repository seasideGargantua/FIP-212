"""W13 研讨课二·项目 A：8 皇后（回溯 + 剪枝）。"""


class _StopSearch(Exception):
    """手算场景：走到第一次回溯就停下。"""


def conflicts(queens, r, c):
    """返回与 (r, c) 冲突的原因列表；空列表表示可以放。"""
    reasons = []
    for pr in range(r):
        pc = queens[pr]
        if pc == c:
            reasons.append("列")
        elif pr - pc == r - c:
            reasons.append("主对角线 r-c")
        elif pr + pc == r + c:
            reasons.append("副对角线 r+c")
    return reasons


def _search(n, solutions, events=None, stop_after_first_backtrack=False):
    queens = []

    def place(r):
        if r == n:
            solutions.append(queens[:])       # 存快照，不能直接 append(queens)
            return
        for c in range(n):
            reasons = conflicts(queens, r, c)
            if reasons:
                if events is not None:
                    events.append(("prune", r, c, reasons[0]))
                continue
            queens.append(c)                  # 做选择
            if events is not None:
                events.append(("place", r, c, None))
            place(r + 1)                      # 递归
            queens.pop()                      # 撤销
            if events is not None:
                events.append(("undo", r, c, None))
        if events is not None:
            events.append(("backtrack", r, None, None))
            if stop_after_first_backtrack:
                raise _StopSearch

    try:
        place(0)
    except _StopSearch:
        pass
    return solutions


def solve_n_queens(n):
    """返回全部解：每个解是 queens 列表，queens[r] = 第 r 行皇后所在列。"""
    return _search(n, [])


def first_backtrack_trace(n):
    """只走到第一次回溯为止，返回事件序列。"""
    events = []
    _search(n, [], events=events, stop_after_first_backtrack=True)
    return events


def show_board(n, queens):
    for r in range(n):
        print(" ".join("Q" if queens[r] == c else "." for c in range(n)))
    print()


def check_solution(n, queens):
    if len(queens) != n:
        return False
    for r in range(n):
        for rr in range(r + 1, n):
            if queens[r] == queens[rr]:
                return False
            if abs(queens[r] - queens[rr]) == abs(r - rr):
                return False
    return True


def main():
    n = 8
    solutions = solve_n_queens(n)
    print(f"==== solve_n_queens({n}) ====")
    print(f"总解数：{len(solutions)}")
    print(f"result[0] = {solutions[0]}")
    print()
    print("把 result[0] 画回棋盘：")
    show_board(n, solutions[0])
    print(f"校验（任意两皇后不同列、不同对角线）：{check_solution(n, solutions[0])}")
    print()

    print("==== 手算到第一次回溯（每行取最小合法列）====")
    queens_so_far = []
    for kind, r, c, info in first_backtrack_trace(n):
        if kind == "place":
            queens_so_far.append(c)
            print(f"  第 {r} 行放列 {c} → queens = {queens_so_far}")
        elif kind == "prune":
            print(f"  第 {r} 行列 {c} ✗（{info}）")
        elif kind == "undo":
            print(f"  撤销第 {r} 行列 {c}")
        elif kind == "backtrack":
            print(f"  第 {r} 行 8 列全冲突 ↩ 回溯，此时 queens = {queens_so_far}")

    assert len(solutions) == 92
    assert check_solution(n, solutions[0])


if __name__ == "__main__":
    main()
