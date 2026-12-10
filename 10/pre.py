from itertools import groupby

def split_mazes(rows):
    paths = {
        (x, y): tile
        for y, row in enumerate(rows)
        for x, tile in enumerate(row.strip())
        if tile in ".@S"
    }
    remaining = set(paths)

    for start in paths:
        if start not in remaining:
            continue

        remaining.remove(start)
        maze = {start: paths[start]}
        stack = [start]

        while stack:
            x, y = stack.pop()
            for neighbor in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    maze[neighbor] = paths[neighbor]
                    stack.append(neighbor)

        xs, ys = zip(*maze)
        yield "\n".join(
            "".join(maze.get((x, y), "#") for x in range(min_x, max_x))
            for y in range(min(ys) - 1, max(ys) + 2)
        ) if (min_x := min(xs) - 1) < (max_x := max(xs) + 2) else ""


with open("1/in.txt") as f:
    regions = [
        "\n\n".join(split_mazes(rows))
        for nonempty, rows in groupby(f, key=lambda line: bool(line.strip()))
        if nonempty
    ]

print("\n\n-\n\n".join(regions))