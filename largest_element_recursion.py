

i = 0
maxi = float("-inf")
def largest_number(li):
    global i, maxi
    if i >= len(li):
        return maxi
    if li[i] > maxi and i < len(li):
        maxi = li[i]
    i += 1
    return largest_number(li)
li = [2,5,1,66,8,3,2]
print(largest_number(li))