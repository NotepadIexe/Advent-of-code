from time import perf_counter
from collections import Counter
t1 = perf_counter()
with open("day1/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    sar = []
    for x in text.split("\n"):
        sar.append(int(x))
    count = Counter(sar)
t2 = perf_counter()
print(t2-t1)    