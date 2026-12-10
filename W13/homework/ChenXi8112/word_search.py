"""W13 可选拓展：网格单词搜索（回溯 + 撤销 visited）。"""


def exist(board, word):
    """判断 word 能否沿上下左右相邻格拼出，同一格不能用两次。"""
    rows, cols = len(board), len(board[0])
    visited = set()

    def dfs(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols):
            return False
        if (r, c) in visited or board[r][c] != word[i]:
            return False
        visited.add((r, c))
        found = any(dfs(r + dr, c + dc, i + 1)
                    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)])  # 右、下、左、上
        visited.remove((r, c))                   # 撤销：只在本条路径禁用
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))


if __name__ == "__main__":
    board = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E'],
    ]
    for word in ("ABCCED", "SEE", "ABCB"):
        print(f"{word}: {exist(board, word)}")
