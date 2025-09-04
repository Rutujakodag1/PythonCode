import array
import numpy as np


li = [2,1,3,4,1,3,5,8]
li1 = array.array('i',li)
print(li1 * 2)



li2 = np.array(li1)
print(li2 * 2)

li3 = li.copy()
mini = float('+inf')
for i in li3:
    if mini > i:
        mini = i
print("mini with logic on list",mini)


print("min with np.min(): ",np.min(li1))
