with open("input.txt") as f:
    m = [l.strip() for l in f.readlines()]
    h, w = len(m), len(m[0])
    trees = {(y, x) for y in range(h) for x in range(w) if m[y][x] == "#"}

    count = 0
    count_2 = 0

    for y in range(h):
        for x in range(w):
            if m[y][x] != "#":
                continue

            max_size = min(h-y, w-x) -1
            for i in range(1, max_size + 1):
                if (
                    (y, x + i) in trees
                    and (y + i, x) in trees
                    and (y + i, x + i) in trees
                ):
                    count += 1

            # Side u = (a, b) with a > 0, b >= 0 picks exactly one side per square;
            # v is u rotated 90°, so (y, x) + {u, v, u+v} are the other corners.
            for a in range(1, h):
                for b in range(0, w):
                    if (
                        (y + a, x + b) in trees
                        and (y - b, x + a) in trees
                        and (y + a - b, x + b + a) in trees
                    ):
                        count_2 += 1
    print(count)
    print(count_2)
