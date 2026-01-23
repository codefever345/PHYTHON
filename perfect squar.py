
# for i in range(1,100):
#     l=[]
#     for j in range(1,i):
#         if i%j==0:
#             l.append(j)
#     s=0
#     for k in l:
#         s+=k
#     if s==i:
#         print(i)


for i in range(1,100):
    l=[]
    for j in range(1,i):
        if i%j==0:
            l.append(j)
    s=0
    for k in l:
        s+=k
    if s==i:
        print(i)            
