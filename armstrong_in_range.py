
n,m = 100,200

for i in range(n, m+1):
    if (i == sum(int(j) ** len(str(i)) for j in str(i))):
        print(i)