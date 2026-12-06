import re
import heapq
from itertools import product

with open("input.txt", "r") as f:
    buttons = f.read().split()

def to_base_8(x):
    t, place = 0, 1
    while x:
        t += (x & 7) * place
        place *= 10
        x >>= 3
    return t

def switch_digits(x, a, b):
    # What in the edgecase
    if x == 0 and a == 0:
        return b

    t, place = 0, 1
    while x:
        digit = x % 10
        t += (b if digit == a else digit) * place
        place *= 10
        x //= 10
    return t

operations = [("", lambda x:x)]
for b in buttons:
    if m := re.fullmatch(r"\[(\d+)\]", b):
        n = int(m.group(1))
        op = lambda x, n=n: x * 10 + n
    elif m := re.fullmatch(r"\[\*(-?\d+)\]", b):
        n = int(m.group(1))
        op = lambda x, n=n: x * n
    elif m := re.fullmatch(r"\[/(-?\d+)\]", b):
        n = int(m.group(1))
        op = lambda x, n=n: x // n
    elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", b):
        a, c = int(m.group(1)), int(m.group(2))
        op = lambda x, a=a, c=c: switch_digits(x, a, c)
    elif b == "[oct]":
        op = to_base_8
    elif b == "[bksp]":
        op = lambda x: x // 10
    
    operations.append((b, op))

seen = set([0])
queue = [0]
while queue:
    x = heapq.heappop(queue)
    for b, op in operations:
        res = op(x)
        if res <= 9999 and not res in seen:
            seen.add(res)
            heapq.heappush(queue, res)
print(sum(seen))