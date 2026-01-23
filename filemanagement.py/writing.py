f=open('aaa.txt','w')
print(f.write('apple,orange,strawberry'))
f.close()
f=open('aaa.txt','r')


print(f.read())