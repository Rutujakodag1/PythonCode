li = [ 4,  2,  6,  8,  2,  6, 10, 16]
s1 = float('inf')
s2 = float('inf')
for i in li:
    if i < s1 and s1 <= s2:
        s1 = i
        s2 = s1
print(s1,s2)

