n = 100230400
print(str(n).replace('0','1'))



str1 = ''.join('1' if i == '0' else i for i in str(n))
print(str1)