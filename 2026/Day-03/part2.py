with open("input.txt", "r") as f:
    grid = [line.strip() for line in f.readlines()]

# Pour chaque arbre, il faut parser ceux qui sont inférieurs à gauche à lui
# Idée : On parse toute la grille et on assigne comme parent dans un dict ?
# On va bruteforce ça avant

def find_all_squares(start_y, start_x):
    total = 0
    for y in range(start_y, len(grid)):
        # On part de start_x + 1 pour éviter de prendre l'arbre start, et éviter de prendre les carrés sur leur côté droit
        for x in range(start_x + 1, len(grid[0])):
            if grid[y][x] == "#":
                delta_y = y - start_y
                delta_x = x - start_x

                # tree3 = (y + delta_x, x - delta_y)
                # tree4 = (start_y + delta_x, start_x - delta_y)
                if y + delta_x >= len(grid) or x - delta_y < 0 or grid[y + delta_x][x - delta_y] != "#":
                    continue
                if start_y + delta_x >= len(grid) or start_x - delta_y < 0 or grid[start_y + delta_x][start_x - delta_y] != "#":
                    continue

                # print(f"Tree found ! Corrdinates :", (start_y, start_x), (y, x), (y + delta_x, x - delta_y), (start_y + delta_x, start_x - delta_y))

                total +=1
    return total

s = 0
for start_y, line in enumerate(grid):
    for start_x, c in enumerate(line):
        if c == "#":
            s += find_all_squares(start_y, start_x)
print(s)

# 15880 : too high !