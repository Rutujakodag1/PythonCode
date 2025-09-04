s = "a banana b"
low = 0
high = len(s)-1
numeric = ' ,:/!@#'
while low <= high:
    if s[low] in numeric:
        s[low] = s[low+1]
        low += 1
    elif s[high] in numeric:
        s[high] = s[high-1]
        high += 1
print(s)
    
    
