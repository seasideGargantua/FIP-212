**组别**：第 2 组  
**成员**：ChenXi8112、liaoyh666、Yishuihan-Jack、shirley2711、Arieleang-lab、smograin、plumesss

## 研讨课一：图的建模与遍历

1. **代码**：`prereq_graph.py`（任务 1：课程先修有向图邻接表）、`friends_bfs.py`（任务 2：好友网 BFS）、`count_components.py`（任务 3：连通分量计数）；只含必做项
2. **手绘关系图**：`directed_graph.jpg`（课程先修有向图，箭头由先修指向后续）、`undirected_graph.jpg`（8 顶点无向好友网）
3. **一句话反思**：建模优先于计算是因为邻接表与边的方向决定了“能算出什么”，本次任务若建模错了（无向边只存单向、先修箭头画反），后续 BFS/DFS 与连通分量算法即使代码正确也会得到错误的可达关系和分量划分。

**研讨课一补充答案**：

- 先修邻接表：`P:{D,DB}`、`D:{A,OS}`、`A:{N}`、`DB:set()`、`OS:{N}`、`N:set()`
- 出度最大：P、D 并列（均为 2）；入度最大：N（为 2，先修 A、OS）
- 好友网按字母序 DFS：A → B → D → C → G → H → F → E
- 好友网 BFS 各手：第 0 手 `{A}`、第 1 手 `{B,C,E}`、第 2 手 `{D,F,G}`、第 3 手 `{H}`，消息 3 手传遍全网
- 连通分量数：4 个，分别为 `{A,B,C,D}`、`{E,F,G,H}`、`{I,J}`、`{K}`（K 为孤立顶点，自成一个分量）

## 研讨课二：最优图算法项目（Prim 与 Dijkstra）

1. **项目 A（Prim 最小生成树）**：代码 `prim.py`，手绘 `prim.jpg`（每步已通网顶点、堆顶最小候选、选中边、累计长度）；`prim(graph, 'A')` 输出 5 条边 `[('A','C',2), ('C','D',1), ('C','B',3), ('D','E',4), ('E','F',6)]`，累计长度 16；被懒删除丢弃的过时条目为 `A-B(4)`、`B-E(5)`、`A-D(6)`、`D-F(7)`、`C-F(8)`
2. **项目 B（Dijkstra 最短路径 + Vibe Coding）**：代码 `dijkstra.py`，手绘 `dijkstra.jpg`（按出队顺序逐行填写距离表，`↓` 标记松弛，手算路径 `S → A → B → C → D → T`）；验证结果 `dist['T'] = 11`、`parent` 链还原路径 `['S','A','C','D','T']`（与手算路径同为 11 分钟）、最优性三角检验 `Optimal? True`
3. **一句话反思**：验证 AI 生成的 Dijkstra 代码时，手算距离表先能发现具体顶点距离与松弛步骤的问题，因为它是逐行对照的基准答案；三角检验适合作为全局必要条件兜底，能确认所有边满足最优性但不易定位具体错在哪一步，且仍需另查 `parent` 链。

**运行方法**：在本目录下运行 `python prereq_graph.py`、`python friends_bfs.py`、`python count_components.py`、`python prim.py`、`python dijkstra.py`。
