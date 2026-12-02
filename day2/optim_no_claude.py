from collections import Counter
from heapq import nlargest, nsmallest
from operator import itemgetter
from time import perf_counter

t1 = perf_counter()

with open("day1/text.txt", "rb") as f:
    count = Counter(map(int, f.read().split()))

second = itemgetter(1)
items = count.items()

top = nlargest(3, items, key=second)                 # same as common[:3]
bottom = nsmallest(3, reversed(items), key=second)   # same as common[-1], [-2], [-3]

maxx = top[0][0] * top[1][0] * top[2][0]
minn = bottom[0][0] * bottom[1][0] * bottom[2][0]

print(maxx, minn)
print(perf_counter() - t1)