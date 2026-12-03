from functools import reduce

counts = {}

with open("input.txt", "r") as f:
    for line in f.readlines():
        x = int(line)
        if x in counts:
            counts[x] += 1
        else:
            counts[x] = 1

first3 = sorted(counts.items(), key=lambda item: item[1], reverse=False)[:3]
print(reduce(lambda x, y: x*y, [x[0] for x in first3]))