packets = [1001 , 1002 , 1003 , 1002 , 1004 , 1005 , 1001 , 1003 , 1002]
d={}
for i in packets:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)        