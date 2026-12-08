from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    seed = f.readline().split()[-1]
    start, length = (int(f.readline().split()[-1]) for _ in range(2))

end = start + length - 1
current = bytearray(seed, "ascii")
n = 1

while len(current) < end:
    current += current[n - 1:2 * n - 1][::-1]
    n += 1

print(current[start - 1:end].decode("ascii"))