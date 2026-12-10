seed = "abcde"
start = 1454
leng = 16
goal = "dceacbed"
nkey = None
l = 1
for x in range(start):
    a: str = ""
    for y in range(l,l+l):
        a = a + str(seed[y-1])
    a = a[::-1]
    seed = seed + a
    l += 1
print(seed[start-1:start+leng-1])
