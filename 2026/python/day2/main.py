from collections import Counter

waypoints = "roygbv"
wl = len(waypoints)

test_programs = [
    "roygbv",
    "vbgyor",
    "vvvvvv"
]

def travel(program: str):
    distance = 0
    for l in program:
        d = waypoints.index(l)
        md = distance % wl
        if md >= d:
            distance += wl
        distance += d - md
    return distance

def travel2(program: str):
    # program is always reordered by packing all same colors together
    # starting from red, then reverse order to orange
    # d increase by 6 while on the same color, but 5 when changing color
    # each gap requires a -1
    counts = Counter(program)
    return sum(n * 6 - 1 for n in counts.values()) + 1 - (wl- len(counts))

for p in test_programs:
    print(travel(p))

with open("input.txt") as f:
    input_program = f.read().strip()
    print(input_program)
    print(travel(input_program))
    print(travel2(input_program))
