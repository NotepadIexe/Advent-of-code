with open("day2/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    road = "roygbv"
    distance = 0
    pos = 0
    for x in text:
        new_pos = road.find(x)
        if pos < new_pos:
            distance += new_pos-pos
        else:
            distance += 6 - (pos - new_pos)
        pos = new_pos
    print(distance)