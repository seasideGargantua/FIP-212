"""run_search 启动脚本调用的命令行入口：python search_cli.py dfs|bfs"""

import sys

from search_maze import MAZE, bfs_distances, bfs_path, dfs_maze

START, END = (0, 0), (5, 0)


def main():
    if len(sys.argv) < 2:
        print("usage: python search_cli.py dfs|bfs")
        return 1
    algo = sys.argv[1]
    if algo == "dfs":
        trace = []
        dfs_maze(MAZE, START, END, trace)
        order = [pos for kind, pos in trace if kind == "visit"]
        print(f"DFS visit order ({len(order)} cells):")
        print("  " + " -> ".join(f"({r},{c})" for r, c in order))
        return 0
    if algo == "bfs":
        dist = bfs_distances(MAZE, START)
        path = bfs_path(MAZE, START, END)
        print(f"BFS shortest path: {len(path) - 1} steps, {len(dist)} reachable cells")
        print("  " + " -> ".join(f"({r},{c})" for r, c in path))
        return 0
    print(f"unknown algo: {algo}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
