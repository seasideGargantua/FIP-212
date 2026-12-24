"""W15 研讨课一任务 1：显式循环、推导式与 map/filter 三方互译。"""


def loop_values():
    """显式循环筛选 3 的倍数并加 10，返回结果列表。"""
    result = []
    for x in range(30):
        if x % 3 == 0:
            result.append(x + 10)
    return result


def comprehension_values():
    """用列表推导式完成同一筛选与变换，返回结果列表。"""
    return [x + 10 for x in range(30) if x % 3 == 0]


def map_filter_object():
    """用 map/filter 完成同一变换，返回惰性迭代器。"""
    return map(lambda x: x + 10, filter(lambda x: x % 3 == 0, range(30)))


def choose_edges(edges):
    """筛选权重不小于 2 的边，返回 'u-v' 字符串列表。"""
    return [f"{u}-{v}" for u, v, w in edges if w >= 2]


def loop_squares():
    """用显式循环生成 10 以内奇数的平方，返回结果列表。"""
    squares = []
    for x in range(10):
        if x % 2 == 1:
            squares.append(x * x)
    return squares


if __name__ == "__main__":
    # 1A：显式循环、推导式、map/filter 三种写法及类型
    loop_result = loop_values()
    print(loop_result, type(loop_result).__name__)
    comp_result = comprehension_values()
    print(comp_result, type(comp_result).__name__)
    iterator = map_filter_object()
    print(type(iterator).__name__, list(iterator))

    # 1B：筛选权重 >= 2 的边
    edges = [("A", "B", 3), ("A", "C", 1), ("B", "C", 4),
             ("B", "D", 2), ("C", "D", 1), ("A", "D", 4)]
    print(choose_edges(edges))

    # 1C：推导式反向改写为显式循环
    print(loop_squares())
