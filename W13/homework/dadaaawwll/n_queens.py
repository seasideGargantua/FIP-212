def solve_n_queens(n):
    result = []
    queens = []

    def is_safe(r, c):
        for pr, pc in enumerate(queens):
            if c == pc or r - c == pr - pc or r + c == pr + pc:
                return False
        return True

    def dfs(r):
        if r == n:
            result.append(queens[:])
            return
        for c in range(n):
            if is_safe(r, c):
                queens.append(c)
                dfs(r + 1)
                queens.pop()

    dfs(0)
    return result


if __name__ == "__main__":
    result = solve_n_queens(8)
    print(result[0])
    print(len(result))
