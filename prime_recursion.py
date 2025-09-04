n = 5
def prime(n,i):
    if i > n//2:
        return "prime"
    if n % i == 0 and i<= n//2:
        return "not prime"
    return prime(n,i+1)

print(prime(n,2))