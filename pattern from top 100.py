n = 5
for i in range(1,n+1):
    print('* '*n)

print()
for i in range(1,n+1):
    print('* '* n) if i == 1 or i == n else print('* ',' '*(n-1),'* ')

print()
for i in range(n+1):
    print(' '*i,'*'*n)

print()
for i in range(n+1):
    print(' '*(n-i),'*'*n)

print()
for i in range(1,n+1):
    print('*'*i)

print()
for i in range(0,n+1):
    print(' '*(n-i),'*'*((2*i)-1))


print()
for i in range(0,n+1):
    print(' '*(n-i),'*',' '*((2*i)-1),'*') if (i != 0 or i != n) else print(' '*(n-i),'*&'*((2*i)-1))







