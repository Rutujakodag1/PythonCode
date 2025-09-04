# n= input()
n='10010'
n = int(n,2)

#Binary -> decimal
print("bin -> decimal",n)

n = '115'
#octa ->decimal     #int(n,8)
print("octa ->decimal",int(n,8))

n = '4d'
#hexadecimal->decimal   #int(n,16)
print("hexadecimal->decimal",int(n,16))

n = '11010100111'
#bin->oct
print("bin->oct",oct(int(n,2)))

n = '2255'
#oct->bin
print("oct->bin",bin(int(n,8)))

n = 77
#decimal -> binary
print("decimal -> binary",bin(n))


#decimal -> hexadecimal
print("decimal -> hexadecimal",hex(n))


#decimal -> octadecial
print("decimal -> octadecial",oct(n))




