from collections import Counter

li = [2,3,5,5,4,2,1,2,3,4,4,4,4,5,6]
lis = Counter(li)
print(lis)

print(lis.values())
print(lis.keys())
print(lis.get(3))
print(lis.items())
print(lis.most_common(3))
print(lis.popitem())
print(lis)




print("##########################")
print()
from collections import deque

de = deque([1,2,3,4,2,4])

print(de)
de.appendleft(10)
de.append(20)

print(de)

de.popleft()
de.pop()
print(de)
print("###########################3333")
from collections import ChainMap
dic1 = { 'a' : 1, 'b' : 2 } 
dic2 = { 'b' : 3, 'c' : 4 } 
dic3 = { 1 : '5' } 
chain = ChainMap(dic1,dic2,dic3)
print(chain)

chain = chain.new_child({1:'d',2:'s'})
print(chain)