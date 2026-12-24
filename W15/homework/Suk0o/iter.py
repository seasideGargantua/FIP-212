from itertools import islice
#Task 1A
result = []
for x in range(30):
    if x % 3 == 0:
        result.append(x + 10)
result2 = list(map(lambda x: x + 10, filter(lambda x: x % 3 == 0, range(30))))
result3 = [x + 10 for x in range(30) if x % 3 == 0]
#Task 1B
edges = [('A', 'B', 3), ('A', 'C', 1), ('B', 'C', 4),
         ('B', 'D', 2), ('C', 'D', 1), ('A', 'D', 4)]
chosen = [u + '-' + v for u, v, w in edges if w > 2]
#Task 1C
squares = [x * x for x in range(10) if x % 2 == 1]
squares2 = []
for x in range(10):
    if x % 2 == 1:
        squares2.append(x * x)
#Task 2A
def fib_gen():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
print(list(islice(fib_gen(), 10)))
g = fib_gen()
print(list(islice(g, 5)))
print(list(islice(g, 5)))
#Task 2B
import io
log = io.StringIO("""INFO user-login
ERROR db-timeout
INFO page-view
ERROR auth-failed
INFO user-logout
ERROR db-timeout
ERROR db-timeout
INFO page-view
ERROR auth-failed
""")

lines  = (line.strip() for line in log)   
errors = (line for line in lines if line.startswith("ERROR"))  # 补全②
counts = {}
for e in errors:
    key = e.split()[1]
    counts[key] = counts.get(key, 0) + 1
print(counts)
#Task 2C
def primes():
    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True
print(list(islice(primes(), 10)))
#sort
a = [3, 1, 2]
print(a.sort())     # None
print(a)            # [1, 2, 3]
a = [3, 1, 2]
print(sorted(a))    # [1, 2, 3]
print(a)            # [3, 1, 2]
#trial
def f1(x, y): return x + y

total = 0
def f2(x):
    global total
    total += x
    return total

def f3(xs): xs.sort();  return xs
def f4(xs): return sorted(xs)
def f5():   return input()
print(f2(1), f2(1))
#Task 2
counts = {}
with open('access.log', encoding='utf-8') as f:
    lines  = (line.strip() for line in f)
    errors = (line for line in lines if 'ERROR' in line)
    for e in errors:
        key = e.split()[1]
        counts[key] = counts.get(key, 0) + 1
print(counts)
counts = {}
with open('fox.txt', encoding='utf-8') as f:
    words = (w for line in f for w in line.split())
    for w in words:
        counts[w] = counts.get(w, 0) + 1
print(counts)
#Task 3A
scores = [88, 72, 95, 72, 60]
ranks = sorted(scores, reverse=True)      # 从高到低的新表
print(ranks)
print(scores)             # 必须仍是原来的顺序
#Task 3B
g = (x * x for x in range(5))
print(list(g))    # [0, 1, 4, 9, 16]
print(list(g))    # []
#Task 3C
from functools import reduce

print(reduce(lambda x, y: x * y, range(1, 6), 1))          # 5! → 120
print(reduce(lambda x, y: x + y, ['F', 'I', 'P'], ''))    # → FIP