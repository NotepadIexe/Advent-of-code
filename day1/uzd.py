from collections import Counter
from time import perf_counter
t1 = perf_counter()
with open("day1/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    sar = []
    for x in text.split("\n"):
        sar.append(int(x))
    count = Counter(sar)
    common = count.most_common()
    #1.Veids #0.001
    """maxx = common[0][0]*common[1][0]*common[2][0]
    minn = common[-1][0]*common[-2][0]*common[-3][0]"""
    #2.Veids # labaks 0.0009
    """maxx = 1
    minn = 1
    for x in range(3):
        maxx = maxx* common[x][0]
    for x in range(1,4):
        minn =minn*common[-x][0]"""
    print(maxx,minn)
t2 = perf_counter()
print(t2-t1)