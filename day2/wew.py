from collections import Counter
with open("day2/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    road = "roygbv"
    distance = 0
    pos = 0
    #2. dala
    """count = Counter(text)
    distance = 0
    for x in count:
        distance += count[x]*6
    a =len(road)
    print(distance,a,1)
    distance = distance - a +1"""
    #1. dala
    """for x in text:
        new_pos = road.find(x)
        if pos < new_pos:
            distance += new_pos-pos
        else:
            distance += 6 - (pos - new_pos)
        pos = new_pos"""
    print(distance) # 244*6 + 243*6 + 176*6 + 153*6 + 134*6 - 5 = 5695