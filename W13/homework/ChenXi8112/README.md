**组别**：第 2 组  
**成员**：ChenXi8112、liaoyh666、Yishuihan-Jack、shirley2711、Arieleang-lab、smograin、plumesss

## 研讨课一：搜索工作坊

1. **代码**：`dfs_maze.py`（任务 1：迷宫 DFS）、`bfs_shortest.py`（任务 3：BFS 最短步数）；可选 `count_regions.py`（任务 2：连通区域计数）、`bfs_path.py`（变式：路径还原）
2. **手绘迷宫图**：`dfs_maze_order.png`（DFS 访问序号 1–14，圈出 `(1,4)`、`(3,4)` 两处回溯）、`bfs_distance_path.png`（BFS 距离图与最短路径箭头）
3. **一句话反思**：迷宫、flood fill、数区域都是“标记已访问 → 扩展邻居 → 走不通退回”（DFS 或 BFS）的同一骨架，区别只在函数返回值与外层是否计数。

## 研讨课二：回溯项目

1. **项目 A（8 皇后）**：代码 `n_queens.py`（项目 A），输出 `result[0] = [0, 4, 7, 5, 2, 6, 1, 3]`、共 92 个解；手绘 `n_queens_backtrack_cropped.png`（✗ 剪枝、↩ 回溯，第一次回溯在 `r = 5`，当时 `queens = [0, 2, 4, 1, 3]`）和 `n_queens_result0_board.png`（`result[0]` 画回棋盘核对）
2. **项目 B（数独）**：代码 `sudoku.py`（项目 B），验证 `Solution valid? True`、`Givens untouched? True`；可选拓展 `word_search.py`（变式：网格单词搜索，`ABCCED`/`SEE` 为 True，`ABCB` 为 False）
3. **一句话反思**：验证 AI 生成的回溯代码时最先检查“撤销”那一行，漏掉或位置不对会让错误分支残留，导致无解或改掉原题数字。

## 研讨课三：bash 与 bat 启动脚本

1. **启动脚本**：`run_search.bat`（研讨课三）
2. **终端截图**：`run_search_success.png`（`dfs` 成功运行）、`run_search_usage.png`（缺参数 usage，退出码 1）
3. **一句话对比**：`$1` / `%1` 是 shell 接过的第 1 个参数，这里用来决定调用哪个 `.py`；`sys.argv` 是 Python 启动后读到的参数列表（`sys.argv[0]` 是脚本名，`sys.argv[1]` 才是第一个参数），如果要让 Python 自己选算法就靠它。

**运行方法**：在本目录下运行 `python dfs_maze.py`、`python bfs_shortest.py`、`python bfs_path.py`、`python count_regions.py`、`python n_queens.py`、`python sudoku.py`、`python word_search.py`；脚本 `run_search.bat dfs` / `run_search.bat`（缺参打印 usage）。
