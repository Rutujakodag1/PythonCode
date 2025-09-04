
def lcm_funct(a,b,lcm = None):
    lcm = max(a,b) if lcm == None else lcm

    if lcm%a == 0 and lcm%b == 0:
        return lcm
    return lcm_funct(a,b,lcm+1)


a,b = 7,3
print(lcm_funct(a,b))