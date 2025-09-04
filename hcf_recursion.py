hcf = 1
i = 1
def hcf_funct(a,b):
    global hcf,i
    m = min(a,b)
    if i > m:
        return hcf
    if a % i == 0 and b % i == 0:
        hcf = i
    i += 1
    return hcf_funct(a,b)


a,b = 2,4
print(hcf_funct(a,b))