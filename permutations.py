from itertools import permutations
import math
# perm = permutations([1,2,3,4])
li = [1,2,3,4,5,6]
perm = permutations(li,2)
perm = [i for i in perm]
print(perm)
print(len(perm))
print("permutation count",math.perm(6,2)) 


from itertools import combinations
comb = permutations('121',2)

comb = [i for i in comb]
print(comb)