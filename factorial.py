def fact(n):
    if n == 1:
        return 1
    return n * fact(n-1)

print(fact(4))

#Factorial from 1 to n:
# n=int(input("Enter the number:"))
# for i in range(1,n+1):
#   fact=1
#   for j in range(1,i+1):
#     fact=fact*j
#   print(fact)