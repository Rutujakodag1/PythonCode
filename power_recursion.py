n = 3
p = 2
def power(n,p):
    if p == 1:
        return n
    p -= 1
    return n * power(n,p)

print(power(n,p))