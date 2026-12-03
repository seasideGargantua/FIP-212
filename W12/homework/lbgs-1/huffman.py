"""项目 A：哈夫曼编码（课后提交版）。

规则（见同目录 AGENTS.md / .cursor/rules/w12.mdc）：
- 每次合并频率最小的两棵；
- 只给叶子分配编码，左 0 右 1；
- 不编造运行结果，全部输出来自本文件真实运行。
"""

import heapq
import itertools


class Node:
    """哈夫曼树结点。不用继承；内部结点 ch 为 None。"""

    __slots__ = ("freq", "ch", "left", "right", "order")

    def __init__(self, freq, ch=None, left=None, right=None, order=0):
        self.freq = freq
        self.ch = ch
        self.left = left
        self.right = right
        self.order = order   # 同频率时的稳定次序，保证结果可复现

    def __lt__(self, other):
        return (self.freq, self.order) < (other.freq, other.order)

    def __repr__(self):
        name = self.ch if self.ch is not None else "*"
        return f"{name}{self.freq}"


def huffman_encode(freq, log=None):
    """{字符: 频率} -> {字符: 编码}；log 非空时按顺序记录每次合并。"""
    counter = itertools.count()
    heap = []
    for ch in sorted(freq):
        heapq.heappush(heap, Node(freq[ch], ch, order=next(counter)))

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        parent = Node(a.freq + b.freq, None, a, b, next(counter))
        heapq.heappush(heap, parent)
        if log is not None:
            log.append((a, b, parent))

    codes = {}

    def walk(node, prefix):
        if node.ch is not None:
            codes[node.ch] = prefix or "0"   # 只有一个字符时给个 "0"
            return
        walk(node.left, prefix + "0")
        walk(node.right, prefix + "1")

    if heap:
        walk(heap[0], "")
    return codes


def is_prefix_free(codes):
    for c1, code1 in codes.items():
        for c2, code2 in codes.items():
            if c1 != c2 and code1.startswith(code2):
                return False, (c2, code2, c1, code1)
    return True, None


def wpl(freq, codes):
    return sum(freq[c] * len(codes[c]) for c in freq)


def show_merge_log(log, codes):
    print("== 合并过程（每次取最小两棵）==")
    for step, (a, b, parent) in enumerate(log, 1):
        print(f"  第 {step} 步：{a.freq} + {b.freq} = {parent.freq}")
    print()
    print("== 编码表（按频率从高到低）==")
    for ch in sorted(codes, key=lambda c: -FREQ[c]):
        print(f"  {ch}: 频率 {FREQ[ch]:>2}  编码 {codes[ch]:<4} 长度 {len(codes[ch])}")


FREQ = {"A": 45, "B": 13, "C": 12, "D": 30, "E": 9, "F": 5}


def main():
    log = []
    codes = huffman_encode(FREQ, log)
    show_merge_log(log, codes)

    ok, bad = is_prefix_free(codes)
    print()
    print(f"前缀无歧义？{ok}" + ("" if ok else f"  冲突：{bad}"))

    value = wpl(FREQ, codes)
    print(f"WPL = {value}（课件期望 261）")

    short = [c for c in codes if FREQ[c] >= 30]
    long_ = [c for c in codes if FREQ[c] <= 13]
    print()
    print("高频字符编码长度：", {c: len(codes[c]) for c in sorted(short)})
    print("低频字符编码长度：", {c: len(codes[c]) for c in sorted(long_)})
    print("高频更短？", all(len(codes[c]) < min(len(codes[d]) for d in long_) for c in short))

    leaves = sorted(codes)
    print()
    print(f"参与编码的字符数 {len(leaves)}，恰为叶子：{len(leaves) == len(FREQ)}")
    assert value == 261, f"WPL 应为 261，实际 {value}"
    assert ok, "编码存在前缀冲突"


if __name__ == "__main__":
    main()
