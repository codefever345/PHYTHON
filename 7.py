a=["apple", "ape", "april"]
# w1=a[0]
# w2=a[1]
# w3=a[2]
# pre=' '
# for i in range(4):
#     if w1[i]==w2[i]==w3[i]:
#         pre+=w1[i]
#     else:
#         break
# print(pre) 
d={}
for i in a:
    for j in i:
        if j in i:
            print(j)