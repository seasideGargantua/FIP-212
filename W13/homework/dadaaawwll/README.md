# W13 搜索与回溯

| 项目 | 内容 |
|---|---|
| 组别 | 第 4 组 |
| 成员 | 肖志滔、戴智信、陈桦涛、唐子昂、高铭键、杨皓天、吴适 |
| 记录员 GitHub 用户名 | dadaaawwll |

## 运行方法

在本目录打开终端。macOS / Linux 用 Bash；Windows 用 Git Bash。代码只用 Python 3 标准库。如果当前环境的 Python 3 命令是 `python`，使用它代替下方的 `python3`。

| 命令 | 结果 |
|---|---|
| `bash run_search.sh dfs` | 打印 `running dfs`，再由 Python 判断起点能否到达终点。 |
| `bash run_search.sh bfs` | 打印 `running bfs`，再由 Python 输出最短步数。 |
| `bash run_search.sh` | 打印 usage，并以状态码 2 退出。非法参数也同样处理。 |
| `python3 n_queens.py` | 打印八皇后的第一个解和总解数。 |
| `python3 sudoku.py` | 求解题面的数独，打印布尔结果和完整盘面。 |
| `python3 -B verify.py` | 复跑文中的验证，检查搜索、八皇后、数独及脚本参数。 |

## 研讨课一：搜索工作坊

`search.py` 实现 `dfs_maze` 和 `bfs_shortest`，四邻居按右、下、左、上检查。BFS 用 `deque.popleft()` 取队首，新格子入队时就标记 `visited`。拓展包含 `count_regions`、`flood_fill` 和 `bfs_with_path`。

- DFS 首次到达终点时的访问序号为 14，回溯点是 6 和 9。
- BFS 最短距离为 5 步，路径为 `[(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0)]`。
- 手绘照片：[DFS 访问顺序](figures/dfs_hand_drawn.jpg) · [BFS 距离和路径](figures/bfs_hand_drawn.jpg)。DFS 图上的圈表示回溯点，BFS 图左侧的箭头表示最短路径。

**一句话反思：** 迷宫、flood fill 和数区域都检查上下左右四个邻居并用 `visited` 避免重复，只需改变哪些格子能访问，以及找到格子之后做什么。

## 研讨课二：回溯项目

项目 A：`n_queens.py` 逐行从小到大选列，放置前检查列、`r-c`、`r+c`。第一次在第 5 行回溯（从 0 开始），当时 `queens = [0, 2, 4, 1, 3]`。退到第 4 行换为第 7 列后，第 5 行仍无合法列；第 4 行也试完，继续退到第 3 行。

```text
[0, 4, 7, 5, 2, 6, 1, 3]
92
```

手绘照片：[首次回溯过程](figures/queens_hand_drawn.jpg) · [首解棋盘](figures/queens_first_hand_drawn.jpg)。

回溯图中各处 × 的冲突原因，以及换列后继续回退时的检查如下。行、列都从 0 开始；同一格有多种冲突时只列一种。

| 试放位置 | 同列冲突 | 主对角线冲突（`r-c`） | 副对角线冲突（`r+c`） |
|---|---|---|---|
| 第 1 行 | 0 | 1 | — |
| 第 2 行 | 0、2 | 3 | 1 |
| 第 3 行 | 0 | — | — |
| 第 4 行（第一次放到列 3） | 0、1、2 | — | — |
| 第 5 行（第一次回退） | 0、1、2、3、4 | 5、6、7 | — |
| 第 4 行（撤掉列 3，继续试到列 7） | 4 | 5、6 | — |
| 第 5 行（再次回退） | 0、1、2、4、7 | 3、5、6 | — |

首解棋盘中，列号、`r-c` 和 `r+c` 三组数各自都不重复。

项目 B：`sudoku.py` 的 `solve_sudoku(board)` 原地填数；解不出来时恢复之前试填的格子并返回 `False`。回溯的三处操作：

| 步骤 | 对应语句 |
|---|---|
| 做选择 | `board[r][c] = num` |
| 递归 | `if dfs(i + 1):` |
| 撤销 | `board[r][c] = 0` |

[实际运行记录](verification.txt) 保存了完整盘面和逐项验证：9 行、9 列、9 个宫分别恰含 1–9，题目的 30 个给定数字全部保留。网格单词搜索放在 `search.py` 的 `word_exists` 中。

**一句话反思：** 先检查递归失败后是否完全撤销刚才的选择，因为试填留下的数字会干扰下一条分支，让本来合法的解被排除。

## 研讨课三：Bash 启动脚本

[合法参数截图](screenshots/01_bfs_success.png) · [缺参数截图](screenshots/02_missing_argument.png)

**一句话对比：** Bash 的 `$1` 是传给启动脚本的第一个参数，Python 的 `sys.argv` 则记录 Python 收到的参数，其中 `sys.argv[0]` 是脚本名，`sys.argv[1]` 是 Bash 转交的算法名。

提交时目录为 `W13/homework/dadaaawwll/`，只把本组目录加入 PR。
