# for i in range(100,1000):
#     s=0
#     temp=i
#     while temp>0:
#         digit=temp%10
#         s+=digit**3
#         temp//=10
#     if i==s:
#             print(i)

for i in range(100,1000):
    s=0
    temp=0
    while temp>0 :
       
        digit=temp%10
        s+=digit**3
        temp//=10
    if s==i:
             print(i)    

 
