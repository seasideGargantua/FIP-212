"""研讨课一：heapify 手算步骤的程序核对（小根堆）。

用法：python heap_trace.py
输出每一步的数组快照，用来核对纸面上的手算结果。
"""


def sift_down(arr, n, i, path):
    """让索引 i 的结点下沉到合适位置；返回最终落点索引。"""
    while True:
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and arr[left] < arr[smallest]:
            smallest = left
        if right < n and arr[right] < arr[smallest]:
            smallest = right
        if smallest == i:
            return i
        arr[i], arr[smallest] = arr[smallest], arr[i]
        path.append((i, smallest))
        i = smallest


def heapify(arr, name=""):
    n = len(arr)
    print(f"== heapify  {name}  初始数组 {arr} ==")
    first = n // 2 - 1
    print(f"  最后一个非叶子结点索引 = n//2 - 1 = {n}//2 - 1 = {first}")
    for i in range(first, -1, -1):
        path = []
        before = arr[:]
        final = sift_down(arr, n, i, path)
        print(f"  索引 {i} 下沉：{before} -> {arr}（交换 {path or '无'}，最终落在索引 {final}）")
    print(f"  完成：{arr}；arr[0] = {arr[0]} 是最小值？{arr[0] == min(arr)}")
    print(f"  堆性质逐个检查：", end="")
    bad = []
    for i in range(n):
        for child in (2 * i + 1, 2 * i + 2):
            if child < n and arr[i] > arr[child]:
                bad.append((i, child))
    print("全部父结点 ≤ 子结点" if not bad else f"违反 {bad}")
    print()
    return arr


def is_heap(arr):
    n = len(arr)
    for i in range(n):
        for child in (2 * i + 1, 2 * i + 2):
            if child < n and arr[i] > arr[child]:
                return False, (i, child)
    return True, None


def main():
    a = heapify([4, 10, 3, 5, 1], "任务 3：[4, 10, 3, 5, 1]")
    assert a == [1, 4, 3, 5, 10], a

    print("== 任务 2 的样例堆 [3, 5, 8, 10, 12, 15] 是否已是小根堆 ==")
    ok, bad = is_heap([3, 5, 8, 10, 12, 15])
    print(f"  是？{ok}" + ("" if ok else f"，首个违反对 {bad}"))
    print()

    b = heapify([10, 5, 3, 8, 2], "变式：[10, 5, 3, 8, 2]")


if __name__ == "__main__":
    main()
