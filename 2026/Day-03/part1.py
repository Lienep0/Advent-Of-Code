with open("input.txt", "r") as f:
    grid = [line.strip() for line in f.readlines()]

treesquares = 0
for y, line in enumerate(grid):
    trees_indexes = []
    for i in range(len(line)):
        if line[i] == "#":
            trees_indexes.append(i)
    for i in range(len(trees_indexes)):
        for j in range(i + 1, len(trees_indexes)):
            tree1x = trees_indexes[i]
            tree2x = trees_indexes[j]

            # tree1 at (y, tree1x)
            # tree2 at (y, tree2x)

            squareside = tree2x - tree1x
            if y + squareside < len(grid) and grid[y + squareside][tree1x] == "#" and grid[y + squareside][tree2x] == "#":
                # print(f"Tree found ! Corrdinates :", (y, tree1x), (y, tree2x), (y + squareside, tree1x), (y + squareside, tree2x))
                treesquares += 1
print(treesquares)