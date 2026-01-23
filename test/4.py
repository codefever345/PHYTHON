     
# tot=0
# with open("test/int3",'r') as file:
#         for line in file:
#             line=line.strip().strip('[]')
#             num=map(int,line.split(','))
#             for i in num:
#                 tot+=i
# with open('test/int4','a') as file2:
#     file2.write(f",{tot}")
           




newlist=[]
with open("test/int3",'r') as file:
        for line in file:
            
            num=list(map(int,line.strip('[]').split(',')))
            tot=0
            for i in num:
                tot+=i
            num.append(tot)
            newlist.append(str(num))    

with open('test/int4','w') as file2:
    file2.write('\n'.join(newlist))                