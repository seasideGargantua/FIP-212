"""W15 研讨课一任务 3：无限素数流生成器。"""

from itertools import islice


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def primes():
    """无限生成素数：2, 3, 5, 7, ...。"""
    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1


if __name__ == "__main__":
    first_ten = list(islice(primes(), 10))
    assert first_ten == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    print("前 10 个素数:", first_ten)
    print("全部断言通过")
