from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = [line.strip() for line in f]

height, width = len(grid), len(grid[0])

print(sum(1 for i in range(height) for j in range(width) if grid[i][j] == "#" for s in range(1, min(height - i, width - j)) if grid[i + s][j] == grid[i][j + s] == grid[i + s][j + s] == "#"))