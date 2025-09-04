import numpy as np
arr = [2,6,1,3,6,2,3,5,5,7,9,9]
arr1 = arr[:len(arr)//2]
arr1.sort()
print(arr1 + arr[len(arr)//2:][::-1])