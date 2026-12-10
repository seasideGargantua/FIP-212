from pathlib import Path
import subprocess

from n_queens import solve_n_queens
from search import END, MAZE, START, bfs_shortest, bfs_with_path, count_regions, dfs_maze, word_exists
from sudoku import PUZZLE, solve_sudoku


def verify_search():
    assert dfs_maze(MAZE, START, END) is True
    assert bfs_shortest(MAZE, START, END) == 5
    steps, path = bfs_with_path(MAZE, START, END)
    assert (steps, path) == (5, [(r, 0) for r in range(6)])
    print("DFS reachable: True")
    print(f"BFS shortest steps: {steps}")
    print(f"BFS shortest path: {path}")

    blocked = ("S#E",)
    assert dfs_maze(blocked, (0, 0), (0, 2)) is False
    assert bfs_shortest(blocked, (0, 0), (0, 2)) == -1
    assert bfs_with_path(blocked, (0, 0), (0, 2)) == (-1, [])
    print("Unreachable maze: DFS False, BFS -1")

    regions = [
        [1, 1, 1, 0, 1, 1],
        [0, 0, 1, 0, 0, 1],
        [1, 0, 0, 0, 1, 0],
        [1, 1, 0, 1, 1, 0],
        [0, 1, 0, 1, 0, 0],
        [0, 0, 0, 1, 1, 1],
    ]
    assert count_regions(regions) == 4
    print("Connected land regions: 4")
    board = ("ABCE", "SFCS", "ADEE")
    for word, expected in (("ABCCED", True), ("SEE", True), ("ABCB", False)):
        actual = word_exists(board, word)
        assert actual == expected
        print(f"{word}: {actual}")


def verify_queens():
    result = solve_n_queens(8)
    assert result[0] == [0, 4, 7, 5, 2, 6, 1, 3]
    assert len(result) == len({tuple(queens) for queens in result}) == 92
    for queens in result:
        assert set(queens) == set(range(8))
        assert len({r - c for r, c in enumerate(queens)}) == 8
        assert len({r + c for r, c in enumerate(queens)}) == 8
    print(f"result[0] = {result[0]}")
    print(f"len(result) = {len(result)}")
    print("All 92 boards have distinct columns and diagonals.")


def verify_sudoku():
    board = [row[:] for row in PUZZLE]
    assert solve_sudoku(board) is True
    digits = set(range(1, 10))
    assert all(set(row) == digits for row in board)
    print("Rows: 9/9 contain the digits 1-9 once each.")
    assert all(set(col) == digits for col in zip(*board))
    print("Columns: 9/9 contain the digits 1-9 once each.")

    for row0 in range(0, 9, 3):
        for col0 in range(0, 9, 3):
            box = {board[r][c] for r in range(row0, row0 + 3)
                   for c in range(col0, col0 + 3)}
            assert box == digits
    print("3x3 boxes: 9/9 contain the digits 1-9 once each.")

    givens = [(r, c) for r in range(9) for c in range(9) if PUZZLE[r][c] != 0]
    assert all(board[r][c] == PUZZLE[r][c] for r, c in givens)
    print(f"Given digits preserved: {len(givens)}/{len(givens)}.")
    for row in board:
        print(*row)

    no_solution = [row[:] for row in PUZZLE]
    no_solution[0][2] = 1
    original = [row[:] for row in no_solution]
    assert solve_sudoku(no_solution) is False
    assert no_solution == original
    print("Unsolvable board: False; input restored.")


def verify_launcher():
    script = Path(__file__).resolve().with_name("run_search.sh")
    for args, expected, output in (
        (["dfs"], 0, "running dfs\nDFS reachable: True"),
        (["bfs"], 0, "running bfs\nBFS shortest steps: 5"),
        ([], 2, "Usage: run_search.sh {dfs|bfs}"),
        (["invalid"], 2, "Usage: run_search.sh {dfs|bfs}"),
    ):
        result = subprocess.run(["bash", script, *args], capture_output=True, text=True)
        assert result.returncode == expected
        assert (result.stdout + result.stderr).strip() == output
        print(f"run_search.sh {' '.join(args) or '(no arguments)'}: exit {result.returncode}")


if __name__ == "__main__":
    verify_search()
    print()
    verify_queens()
    print()
    verify_sudoku()
    print()
    verify_launcher()
