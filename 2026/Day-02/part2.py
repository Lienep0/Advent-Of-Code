seq = "roygbv"
order = "rvbgyo"
program = open("input.txt", "r").read().strip()

program = ''.join(sorted(list(program), key = lambda x:order.index(x)))

distance = 0
current = "r"
for i in program:
    start = seq.index(current)
    dst = seq.index(i)
    if dst <= start:
        distance += 6 - start + dst
    else:
        distance += dst - start
    current = i
print(distance)