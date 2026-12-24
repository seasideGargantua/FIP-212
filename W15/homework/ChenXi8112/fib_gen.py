"""W15 研讨课一任务 2a：yield 无限斐波那契生成器。"""

from itertools import islice


def fib_gen():
    """无限生成斐波那契数列：0, 1, 1, 2, 3, ...。"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    # 前 10 个与同一生成器的两次 islice
    print(list(islice(fib_gen(), 10)))
    g = fib_gen()
    print(list(islice(g, 5)))
    print(list(islice(g, 5)))
