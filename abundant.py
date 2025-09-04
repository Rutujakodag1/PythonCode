n = int(input())
li = [i for i in range(1,(n//2)+1) if n%i == 0]
print("abundant number" if sum(li)>n else "not")