with open("input.txt", "r") as f:
    lines = f.readlines()

seed = lines[0].split()[-1].strip()
start = int(lines[1].split()[-1].strip())
length = int(lines[2].split()[-1].strip())

index = 0
while len(seed) < start + length:
    seed += seed[index:2 * index + 1][::-1]
    index += 1

print(seed[start - 1:start + length - 1])
