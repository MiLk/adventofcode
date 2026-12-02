import heapq
import numbers
from collections import Counter
import math

with open("input.txt") as f:
    numbers = [int(line.strip()) for line in f.readlines() if line.strip()]
    c = Counter(numbers)
    most_n = [ n for n, _ in c.most_common(3)]
    print(most_n, math.prod(most_n))
    least_n = [ n for n, _ in heapq.nsmallest(3, c.items(), key=lambda x: x[1])]
    print(least_n, math.prod(least_n))
