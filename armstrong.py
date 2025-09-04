
n = 153
orig = n
l = 0
while n>0:
    l+=1
    n = n//10
print(l)

n = orig
summ =0
i = 1
while i < l+1:
    summ +=  (n%10)**l
    n //=10
    i += 1

print("Armstrong " if summ == orig else "Not")

    # else:
    #     print("not")