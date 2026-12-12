from sys import argv

def merge(intervals):
    merged = []
    for lo, hi in sorted(intervals):
        if lo > hi:
            continue
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = merged[-1][0], max(merged[-1][1], hi)
        else:
            merged.append((lo, hi))
    return merged

intervals = [(2026, 2026)]

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    for parts in map(str.split, reversed(f.readlines())):
        op = parts[3]
        value = int(parts[4] if op == "+" else parts[2])
        cond, limit = (parts[7], int(parts[8])) if len(parts) > 5 else (None, None)
        candidates = []
        for start, end in intervals:
            lo, hi = (start - value, end - value) if op == "+" else (value - end, value - start)
            if cond == "<":
                candidates.append((max(start, limit), end))
                hi = min(hi, limit - 1)
            elif cond == ">":
                candidates.append((start, min(end, limit)))
                lo = max(lo, limit + 1)
            candidates.append((lo, hi))
        intervals = merge(candidates)

print(sum(hi - lo + 1 for lo, hi in intervals))