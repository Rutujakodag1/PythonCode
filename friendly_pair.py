n = int(input())
m = int(input())
li1 = [i for i in range(1,(n//2)+1) if n%i == 0]
li2 = [i for i in range(1,(m//2)+1) if m%i == 0]

print("friendly pair" if (sum(li1)+n)/n == (sum(li2)+m)/m else "not")