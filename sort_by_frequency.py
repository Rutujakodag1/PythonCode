import numpy as np
from collections import Counter
li = np.array([2,3,1,3,1,2,33,4,5,6,7])
count = Counter(li).most_common()
print(count)

