DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
CONNECTIONS = ["|7F", "-7J", "|LJ", "-LF"]
POSSIBILITIES = "L|FJ-7"

with open("easyinput.txt", "r") as f:
    grid = [[c for c in line.strip()] for line in f.readlines()]
height, width = len(grid), len(grid[0])

def in_bounds(i, j):
    return 0 <= i < height and 0 <= j < width

def print_grid():
    for l in grid:
        print(''.join([x if x != "." else "\033[91mX\033[0m" for x in l]))

def hw(x):
    c = 0   
    while x:
        c += 1
        x &= x - 1
    return c

def count():
    print_times = {"|" : 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for i in range(height):
        for j in range(width):
            if (c := grid[i][j]) in POSSIBILITIES:
                total += print_times[c] * (1000 * j + i + 1)
    return total

def check(i, j):
    if grid[i][j] == ".":
        dot_neighbors = []
        real_connecting_directions = 0
        connecting_directions = 0

        for k in range(4):
            connections = CONNECTIONS[k]
            di, dj = DIRS[k]
            ni, nj = i + di, j + dj

            if in_bounds(ni, nj):
                if grid[ni][nj] != ".":
                    if grid[ni][nj] not in connections:
                        continue
                    else:
                        real_connecting_directions |= 1 << k
                else:
                    dot_neighbors.append((ni, nj))
                connecting_directions |= 1 << k

        if hw(real_connecting_directions) == 2:
            possibility_index = (real_connecting_directions // 2) - 1
        elif hw(real_connecting_directions) == 1 and hw(connecting_directions) == 1:
            possibility_index = ((real_connecting_directions | connecting_directions) // 2) - 1
        elif hw(connecting_directions) == 2:
            possibility_index = (connecting_directions // 2) - 1
        else:
            return
        
        grid[i][j] = POSSIBILITIES[possibility_index]
        for ni, nj in dot_neighbors:
            check(ni, nj)

for i in range(height):
    for j in range(width):
        check(i, j)

print_grid()
print(count())