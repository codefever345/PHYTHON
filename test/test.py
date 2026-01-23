newlist=[]
with open("test/int4",'r') as file:
    for line in file:
        num=list(map(int,line.strip('[]').split(',')))
        total=0
        for i in num:
            total+=i
        num.append(total)
        newlist.append(str(num))
with open('test/int4','w') as file2:
    file2.write('\n'.join(newlist))        

