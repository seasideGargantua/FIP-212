"""W15 研讨课二任务 1：纯函数审判与 sort/sorted 对照。"""


def f1(x, y):
    """返回两数之和（纯函数）。"""
    return x + y


total = 0


def f2(x):
    """累加全局 total 并返回（读写外部状态，不纯）。"""
    global total
    total += x
    return total


def f3(xs):
    """原地排序并返回同一列表（修改参数，不纯）。"""
    xs.sort()
    return xs


def f4(xs):
    """返回排序后的新列表，不改原列表（纯函数）。"""
    return sorted(xs)


def f5():
    """读取输入的字符串（依赖外部输入，不纯）。"""
    return input()


if __name__ == "__main__":
    a = [3, 1, 2]
    sorted_result = a.sort()
    print("a.sort() 返回:", sorted_result)
    print("a.sort() 之后 a:", a)

    a = [3, 1, 2]
    new_list = sorted(a)
    print("sorted(a) 返回:", new_list)
    print("sorted(a) 之后 a:", a)

    total = 0                       # 重置全局计数便于断言
    first = f2(1)
    second = f2(1)
    print("f2(1) 连续两次返回:", first, second)

    source = [3, 1, 2]
    returned = f3(source)
    print("f3 原地修改后:", source)

    source = [3, 1, 2]
    returned = f4(source)
    print("f4 新列表:", returned, "原列表:", source)

    # f5 依赖 input()，为避免交互阻塞此处不调用
