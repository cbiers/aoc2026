from sys import argv

class Interval_List:
    def __init__(self):
        self.intervals = []

    def add_interval(self, start, end):
        self.intervals.append((start, end))

    def get_intervals(self):
        return self.intervals

    def merge_intervals(self):
        if not self.intervals:
            return
        self.intervals.sort()
        merged = [self.intervals[0]]
        for current in self.intervals[1:]:
            last = merged[-1]
            if current[0] <= last[1] + 1:
                merged[-1] = (last[0], max(last[1], current[1]))
            else:
                merged.append(current)
        self.intervals = merged

    def add_value_to_intervals(self, value):
        self.intervals = [(start + value, end + value) for start, end in self.intervals]

    def subtract_value_from_intervals(self, value):
        self.intervals = [(start - value, end - value) for start, end in self.intervals]

    def get_condition_intervals(self, cond, cond_val):
        if cond == "<":
            return [
                (start, min(end, cond_val - 1))
                for start, end in self.intervals
                if start < cond_val
            ]
        elif cond == ">":
            return [
                (max(start, cond_val + 1), end)
                for start, end in self.intervals
                if end > cond_val
            ]
        return self.intervals

    def reflect_intervals(self, value):
        self.intervals = [
            (value - end, value - start)
            for start, end in self.intervals
        ]

    def count(self):
        return sum(end - start + 1 for start, end in self.intervals)

def evaluate_backwards(instructions, interval_list):
    for instr in reversed(instructions):
        new_results = Interval_List()

        for start, end in interval_list.get_intervals():
            value = instr["val"]

            if instr["op"] == "+":
                lo, hi = start - value, end - value
            else:
                lo, hi = value - end, value - start

            if "cond" not in instr:
                new_results.add_interval(lo, hi)
                continue

            limit = instr["cond_val"]

            if instr["cond"] == "<":
                # Instruction executed
                hi = min(hi, limit - 1)

                # Instruction skipped
                start = max(start, limit)

            elif instr["cond"] == ">":
                # Instruction executed
                lo = max(lo, limit + 1)

                # Instruction skipped
                end = min(end, limit)

            if lo <= hi:
                new_results.add_interval(lo, hi)

            if start <= end:
                new_results.add_interval(start, end)

        new_results.merge_intervals()
        interval_list = new_results

    return interval_list

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    instructions = []
    for line in f:
        parts = line.strip().split()
        instructions.append({})
        if parts[3] == "+":
            instructions[-1]["op"] = "+"
            instructions[-1]["val"] = int(parts[4])
        elif parts[3] == "-":
            instructions[-1]["op"] = "-"
            instructions[-1]["val"] = int(parts[2])
        if len(parts) > 5:
            if parts[7] == "<":
                instructions[-1]["cond"] = "<"
                instructions[-1]["cond_val"] = int(parts[8])
            elif parts[7] == ">":
                instructions[-1]["cond"] = ">"
                instructions[-1]["cond_val"] = int(parts[8])

interval_list = Interval_List()
interval_list.add_interval(2026, 2026)
print(evaluate_backwards(instructions, interval_list).count())