a="racecar"
palandrome=True
leng=len(a)
for i in range(leng // 2):
    if a[i]!=a[len(a)-i-1]:
        palandrome=False
    else:
        palandrome=True
if palandrome==True:
    print('palandrome')         
l=[]
k=[]
for i in reversed(a):
    l.append(i)
for i in a:
    k.append(i)
if l==k:
    print('true')  

    
