import array
import numpy as np


li = [2,1,3,4,1,3,5,8]
li1 = array.array('i',li)
print(li1 * 2)



li2 = np.array(li1)
print(li2 * 2)

li3 = li.copy()
maxi = float('-inf')
for i in li3:
    if maxi < i:
        maxi = i
print("maxi with logic on list",maxi)


print("maxi with np.max(): ",np.max(li1))
