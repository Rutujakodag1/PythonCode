import math
n = int(input())
m = int(input())
print(math.lcm(n,m))
lcm = 0
i = 1
while i>=0:
    if i%n == 0 and i%m == 0:
        lcm = i
        break
    i+=1
print(lcm)