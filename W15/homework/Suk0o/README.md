## 基本信息
**组别**：第六组  
**成员**：徐成运  姜宇翔 李沛轩 欧子端 姜航 张一驰  
**备注**：由于本次任务较为简单，所有工作均由本人（徐成运）完成  
#### 各代码文件的运行方法
使用VScode直接打开
## 研讨课一
#### 三方互译代码
已保存在`iter.py`的`#Task 1A` `#Task 1B` `#Task 1C`中
#### `yield` 生成器与流式管道
 **任务 2A fib_gen() 前 6 次 next() 的 (a, b) 手工模拟记录：**    
| `n` | 手工模拟记录 |
|:---|:---|
|1|0|
|2|1|
|3|1|
|4|2|
|5|3|
|6|5|

**islice 前 10 项输出：**    
| islice() 项数|输出|
|:---|:---|
|1|0|
|2|1|
|3|1|
|4|2|
|5|3|
|6|5|
|7|8|
|8|13|
|9|21|
|10|34|

**同一生成器连续两次 islice(g, 5) 的预测与验证：**    
|islice(g, 5)次数|预测|实际|
|:---|:---|:---|
|1|[0, 1, 1, 2, 3]|[0, 1, 1, 2, 3]|
|2|[5, 8, 13, 21, 34]|[5, 8, 13, 21, 34]|

**任务 2b 基于 io.StringIO 的流式日志错误统计代码**    
已保存在`iter.py`的`#Task 2B`中
**`counts`输出**    
`{'db-timeout': 3, 'auth-failed': 2}`   
**任务 3 无限素数流 primes**
代码：已保存在`iter.py`的`#Task 2C`中    
输出：`[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]`   
#### 一句话反思
“只能消费一次”降低了生成器的内存占用，让它更加”经济实惠“
## 研讨课二
#### 纯函数审判
四行输出记录：
```
None
[1, 2, 3]
[1, 2, 3]
[3, 1, 2]
```
|函数|是否？|理由|
|----|----|----|
|f1|是|固定输出固定结果
|f2|否|修改了全局变量，且该变量参与了运算
|f3|是|固定输出固定结果
|f4|是|固定输出固定结果
|f5|否|输入为空，返回却总是input()

连续调用两次f1，第一次为1，第二次为2
#### `with open` 真文件与词频改写
两段代码：已保存在`iter.py中`
报错原文：
Traceback (most recent call last):
  File "c:\Users\ASUS\Desktop\Suk0o\iter.py", line 89, in <module>
    for e in errors:
             ^^^^^^
  File "c:\Users\ASUS\Desktop\Suk0o\iter.py", line 88, in <genexpr>
    errors = (line for line in lines if 'ERROR' in line)
                               ^^^^^
  File "c:\Users\ASUS\Desktop\Suk0o\iter.py", line 87, in <genexpr>
    lines  = (line.strip() for line in f)
                                       ^
ValueError: I/O operation on closed file.
两个count结果
```
{'db-timeout': 3, 'auth-failed': 2}
{'the': 6, 'quick': 2, 'brown': 1, 'fox': 3, 'jumps': 1, 'over': 1, 'lazy': 2, 'dog': 3, 'is': 2, 'and': 2, 'play': 1, 'together': 1}
```
#### 函数式改写与代码阅读
代码：都已保存在`iter.py`   
输出：   
```
[95, 88, 72, 72, 60]
[88, 72, 95, 72, 60]
[0, 1, 4, 9, 16]
[]
120
'FIP'
```
#### 一句话反思
纯函数更好测是因为其固定的输入绑定固定的输出。