"""W15 研讨课二任务 3B：生成器只能消费一次。"""


if __name__ == "__main__":
    g = (x * x for x in range(5))
    print(list(g))
    print(list(g))
