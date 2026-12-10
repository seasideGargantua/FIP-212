# W13 搜索与回溯作业（第 5 组）

| 组别 | * |
|:---|:---|
| 成员 | * |

| 研讨课 | 交付物 |
|:---|:---|
| 一、搜索工作坊 | [`search_maze.py`](search_maze.py)、`maze_dfs.jpg`、`maze_bfs.jpg` |
| 二、回溯项目 | [`n_queens.py`](n_queens.py)、`queens8.jpg`、[`sudoku.py`](sudoku.py) |
| 三、bash / bat 脚本 | [`run_search.bat`](run_search.bat)（[`run_search.sh`](run_search.sh) 备用）、`run_search_ok.png`、`run_search_usage.png` |

所有数字都来自本机真实运行（Python 3.12，标准库只有 `deque`）。

## 1. 运行方法

```powershell
cd W13/homework/lbgs-1
python search_maze.py     # 迷宫 DFS 序号 + 回溯点 + BFS 距离 + 连通区域
python n_queens.py        # 8 皇后全部解、result[0]、手算到第一次回溯
python sudoku.py          # 数独求解 + 三项验证（含「漏掉撤销」反例）
run_search.bat dfs        # 合法参数：打印 running dfs 再调用 search_cli.py
run_search.bat            # 缺参数：打印 usage，exit code 1
```

`run_search.sh` 是同一逻辑的 bash 版（macOS/Linux/Git Bash 用 `./run_search.sh dfs`）；本机没装 bash，只实测了 `.bat`，两张截图也都是 `.bat` 的。

## 2. 任务 1：迷宫 DFS

![迷宫 DFS 访问序号](maze_dfs.jpg)

方向优先级「右 → 下 → 左 → 上」，从 `S=(0,0)` 出发，14 个可达格子全部访问到：

```text
 1(S)  2   3   4   #   #
  .    #   #   5   6   #
  .    #   #   7   #   #
 12   11  10   8   9   #
 13    #   #   #   #   #
 14(E) #   #   #   #   #
```

访问顺序：`(0,0)→(0,1)→(0,2)→(0,3)→(1,3)→(1,4)→(2,3)→(3,3)→(3,4)→(3,2)→(3,1)→(3,0)→(4,0)→(5,0)`

**回溯点 2 个**：`(1,4)`（序号 6，右边是墙、上边回 (0,4) 是墙、下边到 (2,4) 是墙，走不动只好退回 (1,3)）和 `(3,4)`（序号 9，三个方向都是墙或已访问，退回 (3,3)）。

代码补全两处：

```python
def dfs(r, c):
    if (r, c) == end:
        return True
    visited.add((r, c))                      # 补全①：标记当前格子
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) \
           and maze[nr][nc] != '#' \
           and (nr, nc) not in visited:      # 补全②：还缺 (nr, nc) not in visited
            if dfs(nr, nc):
                return True
    return False
```

**思考①：删掉 `visited.add` 直接运行会怎样？** 真实测到的是 `RecursionError: maximum recursion depth exceeded`。因为两个相邻的可走格子会互相递归——`(0,0)` 走进 `(0,1)`，`(0,1)` 又能「往回走」进 `(0,0)`，来回打转永远到不了终点，递归栈越堆越深直到爆掉。`visited` 就是用来挡住这条回头的路。

## 3. 任务 2：连通区域计数

`1` 为陆地、上下左右连通，共 **4 片**区域：

| 区域 | 格数 | 坐标 |
|:---|:---|:---|
| 1 | 4 | (0,0) (0,1) (0,2) (1,2) |
| 2 | 3 | (0,4) (0,5) (1,5) |
| 3 | 4 | (2,0) (3,0) (3,1) (4,1) |
| 4 | 7 | (2,4) (3,3) (3,4) (4,3) (5,3) (5,4) (5,5) |

外层循环扫到每片的**第一块没访问过的陆地**时触发一次 `flood_fill`，所以一共触发 **4 次**（正好等于片数）。

```python
def count_regions(grid):
    visited = set()
    count = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1 and (r, c) not in visited:   # 补全①
                flood_fill(grid, r, c, visited)
                count += 1                                  # 补全②
    return count
```

**思考②：`count += 1` 写进 `flood_fill` 里会数出什么？** 数的是**格子数**而不是**片数**：每次感染一个新格子都加一，这份地图会得到 `4+3+4+7 = 18`，而不是 4。因为 `flood_fill` 是被调用来「染一整片」的，它内部每步只代表一个格子。

## 4. 任务 3：BFS 距离标注

![BFS 最短距离与最短路径](maze_bfs.jpg)

```text
 0(S) 1   2   3   #   #
 1    #   #   4   5   #
 2    #   #   5   #   #
 3    4   5   6   7   #
 4    #   #   #   #   #
 5(E) #   #   #   #   #
```

- S 到 E 的最短距离 = **5 步**，路径 `(0,0)→(1,0)→(2,0)→(3,0)→(4,0)→(5,0)`（图中红色箭头）。
- 可达格子 **16 个**，最大距离 7（右下角 (3,4) 那一块，要绕到 (2,3)=5 再往下走）。
- **和 DFS 不一样**：DFS 第一次到达 E 时已经访问了 14 个格子（序号 14 才踩到 E），而不看步数、只看先撞上谁；BFS 按层扩散，第一次弹出 E 时 5 步就是最短的 5 步。

代码补全：

```python
if 0 <= nr < len(maze) and 0 <= nc < len(maze[0]) \
   and maze[nr][nc] != '#' and (nr, nc) not in visited:
    visited.add((nr, nc))            # 补全①：入队即标记
    queue.append((nr, nc, d + 1))    # 补全②：步数 +1
```

**思考③：为什么不把 `visited.add` 写在 `popleft()` 之后？** 因为那样同一个格子会在「被弹出之前」被它的多个邻居各自入队一次。队列里出现大量重复元素，最坏是指数级膨胀；而且可能先弹出一个「走了远路才到」的副本，距离就不对了。入队那一刻就标记，保证每个格子只进队一次——这也正是 BFS 第一次到达即最短的原因。

顺带一提：`list.pop(0)` 是 O(n) 的搬移，本题要求用 `deque.popleft()`（O(1)）。

**变式：路径还原。** 入队时记 `parent[(nr, nc)] = (r, c)`，到达终点后从终点沿 parent 回溯到起点再反转，实测得到 `[(0,0), (1,0), (2,0), (3,0), (4,0), (5,0)]`——和课件给的答案一致。

## 5. 项目 A：8 皇后手动回溯

![8 皇后：手算到第一次回溯](queens8.jpg)

按「每行放最小的合法列」逐行试：

```text
第 0 行：列 0                                    queens = [0]
第 1 行：列 0 ✗(列)  列 1 ✗(主对角线 r-c)  列 2 ✔ queens = [0, 2]
第 2 行：列 0 ✗(列)  1 ✗(副对 r+c)  2 ✗(主对)  3 ✗(主对)  列 4 ✔ queens = [0, 2, 4]
第 3 行：列 0 ✗(列)  列 1 ✔                     queens = [0, 2, 4, 1]
第 4 行：列 0 ✗(列)  1 ✗(列)  2 ✗(列)  列 3 ✔   queens = [0, 2, 4, 1, 3]
第 5 行：8 列全冲突 ↩ 回溯
```

- **第一次回溯发生在第 5 行**，当时 `queens = [0, 2, 4, 1, 3]`。
- 第 5 行 8 个候选列的冲突原因分别是：列 0 同列、列 1 副对角线、列 2 同列、列 3 主对角线、列 4 同列、列 5/6/7 主对角线（图中 ✗ 旁的「列 / 主 / 副」就是原因）。
- 退回到第 4 行，把皇后从列 3 挪到下一个合法列；第 5 行若仍全冲突，再往第 3 行退（课堂上手算停在这里）。

运行结果（`python n_queens.py`）：

```text
总解数：92
result[0] = [0, 4, 7, 5, 2, 6, 1, 3]
```

把 `result[0]` 画回棋盘核对，任意两皇后不同列、不同对角线，校验结果 `True`：

```text
Q . . . . . . .
. . . . Q . . .
. . . . . . . Q
. . . . . Q . .
. . Q . . . . .
. . . . . . Q .
. Q . . . . . .
. . . Q . . . .
```

**思考④：剪枝在「放置前检查」还是「放置后检查」更省？** 放置前检查更省：`conflicts()` 在落子之前就问「这一列和两条对角线有没有人」，冲突就根本不去改棋盘、不进递归；如果先放上去再检查、发现不合法才撤销，就白改两次状态、白进一层函数调用。回溯的剪枝原则就是「能在上一层砍掉的，绝不带到下一层」。

## 6. 项目 B：数独求解器（Vibe Coding）

三要素在代码里的位置（[`sudoku.py`](sudoku.py)）：

| 要素 | 代码 |
|:---|:---|
| 做选择 | `board[r][c] = x` |
| 递归 | `if solve_sudoku(board, stats): return True` |
| 撤销 | `board[r][c] = 0` |

真实运行结果：

```text
solve_sudoku(board) 返回：True
尝试放置次数：4208；撤销次数：4157
```

解出的盘面：

```text
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
------+-------+------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

三项验证：

| 验证 | 结果 |
|:---|:---|
| 每行 / 每列 / 每个 3×3 宫都是 1–9 无重复 | `True` |
| 原题给定数字一个都没被改 | `True` |
| 把「撤销」那一行删掉（`solve_sudoku_no_undo`） | 返回 `False`，盘面合法性 `False` |

最后一项就是这道题的意义：**没有撤销，代码跑不出正确答案**。因为一旦某个分支失败，被写进盘面的错误数字会一直留在那儿，后续所有分支都在这块「脏盘面」上判断合法性，最后只能一路失败返回 `False`。

**思考⑤：数独的「状态」和「选择」是什么？决策树每一层对应什么？** 状态 = 当前已经填到哪一格（第一个空格的位置）+ 盘面上已填的数字；选择 = 这个空格填 1–9 里的哪一个；决策树的每一层 = **下一个空格**，每个结点的分支 = 该空格 9 种候选数字（剪枝后只剩合法的那几个）。所以树的深度就是空格数，最坏 81 层。

## 7. 研讨课三：启动脚本

[`run_search.bat`](run_search.bat) 的核心逻辑：

```bat
set algo=%1
if "%algo%"=="" goto usage
if /i "%algo%"=="dfs" goto run
if /i "%algo%"=="bfs" goto run
goto usage

:run
echo running %algo%
python search_cli.py %algo%
exit /b 0

:usage
echo usage: run_search.bat dfs^|bfs
exit /b 1
```

![合法参数运行成功](run_search_ok.png)

![缺参数打印 usage](run_search_usage.png)

两张截图是真实运行的输出（`run_search_output.txt` 里也有文本）：合法参数打印 `running dfs` 后调用 `search_cli.py` 跑出 DFS 访问顺序；缺参数打印 `usage: run_search.bat dfs|bfs` 并以 `exit code 1` 结束。

**一句话对比：脚本的 `%1` / `$1` 和 Python 的 `sys.argv` 各管什么？** 脚本参数管「把用户在终端敲的字符串接住、判断合不合法、再原样递给 Python」；`sys.argv` 管「在 Python 里接住这串参数，按位置（`sys.argv[1]`）解析成程序能用的值」——前者是**调度层的传参**，后者是**程序层的取值**。

## 8. 三句话反思汇总

1. **迷宫、flood fill、数区域的代码骨架为什么可以互相迁移？** 三者都是「一个格子 + 四个邻居 + 一个 visited 集合」：visited 保证不重复、四方向循环负责扩散；差别只在外层目的——迷宫找到终点就 `return True` 立刻收手，flood fill / 数区域则把整块染完再换下一个起点。
2. **验证 AI 生成的回溯代码时，最先检查哪一点？** 先找「撤销」那一行（`board[r][c] = 0` / `queens.pop()`）：没有它，失败的尝试会污染盘面，后面所有分支都在错误状态上判断，代码看着能跑其实全错——这一点我们没有只靠读代码，而是真的删掉那行跑了一遍，返回 `False`。
3. **脚本参数 vs `sys.argv`？** 见上一节：`%1`/`$1` 是调度层的传参，`sys.argv` 是程序层的取值，中间靠 `python xxx.py "$1"` 这一行接上。

## 9. AI 使用说明

- AI 帮助的部分：*
- 本人手写与验证的部分：*
