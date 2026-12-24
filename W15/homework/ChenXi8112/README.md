**组别**：第 2 组  
**成员**：ChenXi8112、liaoyh666、Yishuihan-Jack、shirley2711、Arieleang-lab、smograin、plumesss

## 研讨课一：函数式工作坊

1. **三方互译**：`functional_translation.py`
   - **1A 显式循环**：结果为 `[10, 13, 16, 19, 22, 25, 28, 31, 34, 37]`，类型 `list`。
   - **1A 列表推导式**：`[x + 10 for x in range(30) if x % 3 == 0]`，结果同上，类型 `list`。
   - **1A map/filter**：`list(map(lambda x: x + 10, filter(lambda x: x % 3 == 0, range(30))))`；未兑现时 `map` 对象是迭代器，`list(...)` 兑现后为 `list`。
   - **1B 边权筛选**：`chosen = [f"{u}-{v}" for u, v, w in edges if w >= 2]`，结果为 `['A-B', 'B-C', 'B-D', 'A-D']`。
   - **1C 反向改写**：
     ```python
     squares = []
     for x in range(10):
         if x % 2 == 1:
             squares.append(x * x)
     ```
     结果为 `[1, 9, 25, 49, 81]`。
2. **yield 生成器与流式管道**：`fib_gen.py`（2a）、`log_stream.py`（2b）
   - **2a 手工模拟**（前 6 次 `next()` 暂停在 `yield` 时）`(a, b)` 依次为 `(0,1)`、`(1,1)`、`(1,2)`、`(2,3)`、`(3,5)`、`(5,8)`，产出的值依次为 `0, 1, 1, 2, 3, 5`。
   - `list(islice(fib_gen(), 10))` → `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]`。
   - 同一生成器 `g` 连续两次 `islice(g, 5)`：第一次 `[0, 1, 1, 2, 3]`，第二次 `[5, 8, 13, 21, 34]`（第 6–10 个）；生成器只暂停不重置，第二次从上次暂停处继续。
   - **2b StringIO 管道**：① 源为 `log`；② 过滤条件为 `"ERROR" in line`；`counts` 为 `{'db-timeout': 3, 'auth-failed': 2}`。管道逐行惰性处理，真实文件流中任意时刻内存里只有当前一行；`StringIO` 本身持有源字符串，但管道不额外缓存全部行。
3. **无限素数流**：`primes_stream.py`，在 `is_prime(n)` 成立处补 `yield n`；`list(islice(primes(), 10))` → `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]`。
4. **一句话反思**：生成器为什么只能消费一次？——生成器保存的是一份只能向前推进的执行状态，`next()` 消费后不会回退或重放已产出的元素，耗尽后再次迭代即为空。

## 研讨课二：纯函数、还账与改写

1. **纯函数审判与 `sort`/`sorted` 对照**：`pure_functions.py`
   - 四行输出：`None` / `[1, 2, 3]` / `[1, 2, 3]` / `[3, 1, 2]`（`list.sort()` 原地排序返回 `None`，`sorted()` 返回新表不改原表）。
   - 纯函数判断表：

     | 函数 | 纯？ | 理由 |
     |:---|:---|:---|
     | f1 | 是 | 只依赖参数并返回结果，无副作用，同样输入永远同样输出 |
     | f2 | 否 | 修改全局变量 `total`，连续调用 `f2(1)` 两次分别返回 `1`、`2` |
     | f3 | 否 | 原地调用 `xs.sort()` 修改了传入列表，属于副作用 |
     | f4 | 是 | 用 `sorted(xs)` 返回新表，不修改参数，无外部状态依赖 |
     | f5 | 否 | 依赖外部输入 `input()`，同样调用可能得到不同结果 |

2. **`with open` 真文件与词频改写**：`error_counts.py`（access.log 错误统计）、`word_freq.py`（fox.txt 词频）（本目录附按任务内容自编的示例数据 `access.log` 与 `fox.txt`）
   - `access.log` 的 `counts` 与研讨课一 2b 相同：`{'db-timeout': 3, 'auth-failed': 2}`。
   - 把 `for e in errors` 挪到 `with` 外后消费生成器，报错原文：`ValueError: I/O operation on closed file.`。
   - `with` 一句话保证：离开代码块时（无论正常结束还是中途 `raise`）一定调用 `__exit__` 关闭文件，避免资源泄漏，因此消费文件生成器的循环必须写在 `with` 块内。
   - `fox.txt` 词频：`the`（小写）出现 6 次（`The` 大写另出现 2 次）；完整词频见脚本输出。中途若 `raise`，文件仍会被关闭（脚本已验证 `f.closed` 为 `True`）。
3. **函数式改写与代码阅读**：`ranked_scores.py`（3A）、`generator_once.py`（3B）、`reduce_fold.py`（3C）、`code_reading.py`（3D）
   - **3A 名次不改原表**：`ranks = sorted(scores, reverse=True)` → `[95, 88, 72, 72, 60]`，原 `scores` 仍为 `[88, 72, 95, 72, 60]`；用 `sorted` 而不是 `.sort()`；`sorted` 是稳定排序，两个 72 的相对先后不变。
   - **3B 生成器只能走一遍**：第一次 `list(g)` → `[0, 1, 4, 9, 16]`，第二次 `list(g)` → `[]`；因为生成器已被第一次消费耗尽，第二次没有剩余元素可产出。
   - **3C reduce 收口**：`reduce(lambda a, b: a * b, range(1, 6), 1)` → `120`；`reduce(lambda a, b: a + b, ['F', 'I', 'P'], '')` → `'FIP'`。求和优先 `sum(xs)`：内置实现更简洁高效、初值语义明确，无需导入 `reduce` 和写 lambda，可读性更好。
   - **3D 代码阅读**：两行分别打印 `None` / `[95, 88, 72, 72, 60]`；错误在 `ranks = scores.sort(reverse=True)`，因为 `list.sort()` 原地排序并返回 `None`；修正为 `ranks = sorted(scores, reverse=True)`。
4. **一句话反思**：纯函数为什么更好测？——输出只由输入决定且不改变外部状态，测试无需准备环境、清理副作用或按特定顺序运行，同一输入可直接重复断言。

**运行方法**：在本目录下运行 `python functional_translation.py`、`python fib_gen.py`、`python log_stream.py`、`python primes_stream.py`、`python pure_functions.py`、`python error_counts.py`、`python word_freq.py`、`python ranked_scores.py`、`python generator_once.py`、`python reduce_fold.py`、`python code_reading.py`。
