"""W15 研讨课二任务 3C：reduce 收口。"""

from functools import reduce

if __name__ == "__main__":
    print(reduce(lambda a, b: a * b, range(1, 6), 1))
    print(reduce(lambda a, b: a + b, ["F", "I", "P"], ""))
