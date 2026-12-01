from collections import Counter
with open("day1/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    sar = []
    for x in text.split("\n"):
        sar.append(int(x))
    count = Counter(sar)
    print(count)