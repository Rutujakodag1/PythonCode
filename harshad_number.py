n = int(input())
orig= n
summ = 0
while n>0:
    summ += n%10
    n = n//10
print("harshad number"if orig%summ==0 else "not")

n = orig
summ = sum(int(i) for i in str(n))
print(orig%int(summ)==0)