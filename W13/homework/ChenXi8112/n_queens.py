"""W13 研讨课二项目 A：8 皇后回溯。

queens[r] = 第 r 行皇后所在的列号；逐行放置，每行从最小列号试起。
"""


def solve_n_queens(n):
    """返回全部解；每个解是 queens 列表。"""
    results, queens = [], []
    cols, d1, d2 = set(), set(), set()   # 列、r-c、r+c 的排除缓存

    def dfs(r):
        if r == n:
            results.append(queens[:])        # 存快照，不存引用
            return
        for c in range(n):
            if c in cols or r - c in d1 or r + c in d2:
                continue
            queens.append(c)                 # 做选择
            cols.add(c); d1.add(r - c); d2.add(r + c)   # 加排除缓存
            dfs(r + 1)                       # 递归
            queens.pop()                     # 撤销
            cols.remove(c); d1.remove(r - c); d2.remove(r + c)  # 撤销

    dfs(0)
    return results


if __name__ == "__main__":
    result = solve_n_queens(8)
    print("解的个数:", len(result), "（8 皇后应为 92）")
    print("result[0]:", result[0])
