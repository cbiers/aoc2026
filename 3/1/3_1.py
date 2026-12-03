from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = [line.strip() for line in f]

count = 0
height = len(grid)
width = len(grid[0])

for i in range(height):
    for j in range(width):
        if grid[i][j] == "#":
            for size in range(1, min(height - i, width - j)):
                if grid[i + size][j] == grid[i][j + size] == grid[i + size][j + size] == "#":
                    count += 1
            
print(count)