import numpy as np

arr = np.array([1,2,3,4,5,6,7,8,9])
print(arr)
l = 0
h = len(arr) - 1

while l <= h:
    arr[l],arr[h] = arr[h],arr[l]
    l += 1
    h -= 1
print(arr)

