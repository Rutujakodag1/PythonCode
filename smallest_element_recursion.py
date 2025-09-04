

i = 0
mini = float("inf")
def smallest_number(li):
    global i, mini
    if i >= len(li):
        return mini
    if li[i] < mini and i < len(li):
        mini = li[i]
    i += 1
    return smallest_number(li)
li = [2,5,1,66,8,3,2]
print(smallest_number(li))