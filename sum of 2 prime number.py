n = 13
f = 0
li = []

for i in range(2,n+1):
    f=0
    for j in range(2,(i//2)+1):
        if i % j == 0:
            f = 1
            break
    if f == 0:
        li.append(i)
    # print(j)

print(li)

low = 0
high = len(li)-1

target = 14
summ = 0
while low <= high:
    summ = li[low] + li[high]
    if target == summ:
        print(li[low],li[high])
        f = 1
        break
    elif target < summ:
        high -= 1
    else:
        low += 1
if f == 0:
    print("no value found")


