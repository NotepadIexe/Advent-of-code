with open("day3/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    sar = []
    for x in text.split("\n"):
        sar.append(x)

    found = 0
    r = 0
    for row in sar:
        c = 0
        for ch in row:
            if ch == "#":
                d = 1
                while d < len(sar) and d < len(row):
                    if r + d < len(sar) and c + d < len(row):
                        if row[c + d] == "#" and sar[r + d][c] == "#" and sar[r + d][c + d] == "#":
                            print("square at", r, c, "side", d, "dots", d - 1)
                            found += 1
                    d += 1
            c += 1
        r += 1
    print(found)