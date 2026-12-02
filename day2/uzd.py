from collections import deque
with open("day2/text.txt", "r", encoding="utf-8") as file:
    text = file.read()
    sar1 = []
    for x in text:
        sar1.append(x) 
    road = "roygbv"
    distance = 0
    for x in sar1[:-1]:
        for y in sar1[0:]:
            if pos < new_pos:
                distance += new_pos-pos
            else:
                6 - (pos - new_pos)
                """a = road.find(x)
                b = road.find(y)
                if a > b:
                    distance += a-b
                else:
                    pos = 0
                    for x in road:
                        new_pos = text.find(x)

                        pos = new_pos"""
                    """rinda = deque()
                    b = road.find(y)
                    rinda.append("r")
                    rinda.append("o")
                    rinda.append("y")
                    rinda.append("b")
                    rinda.append("v")
                    z = 5-b
                    while x != y:
                        x = rinda[0]
                        print(x,y,z)
                        rinda.popleft()
                        z += 1
                    distance += z"""
    print(distance)


                
                

  

         
