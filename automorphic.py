n = int(input())
n2 = n**n
print("automorphic" if str(n) == str(n2)[-len(str(n)):] else "not")