a=0
b=1
print(a,b)
for i in range(8):
    a,b=b,a+b
    print(b,end=" ")