import re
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

possiblenumbers = set()
for f1, f2, f3 in product(operations, repeat=3):
    b1, op1 = f1
    b2, op2 = f2
    b3, op3 = f3

    res = op1(op2(op3(0)))
    if res not in possiblenumbers:
        print(f"{res} : {b3} {b2} {b1}")
        possiblenumbers.add(res)
print(sum(possiblenumbers))
