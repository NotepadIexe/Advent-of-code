# atb: rchfddcqnrchfnwd
seed = "hrcqnwdf"
start = 1454 #+ 100000000000000
leng = 16
l = 1
while len(seed) < start-1+leng:
    a: str = ""
    for y in range(l,l+l):
        a = a + str(seed[y-1])
    a = a[::-1]
    seed = seed + a
    l += 1  
print(seed[start-1:start+leng-1])


