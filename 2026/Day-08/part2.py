from math import isqrt

with open("input.txt", "r") as f:
    lines = f.readlines()

seed = lines[0].split()[-1].strip()
start = int(lines[1].split()[-1].strip()) + 100000
length = int(lines[2].split()[-1].strip())

N = 123093543
n = (-1 + isqrt(1 + 8 * N)) // 2