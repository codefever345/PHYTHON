# k=5
# a=[[5,4],
#    [6,4]]
# result=[[0,0],[0,0]]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         result[i][j]=a[i][j]*k
# print(result)        
# print(len(a[1]))


k = 3

a = [
    [2, 5, 7],
    [4, 9, 6],
    [1, 8, 3]
]
b=[[0,0,0],[0,0,0],[0,0,0]]
rowsum=[]

for i in range(len(a)):
    for j in range(len(a[0])):
        if a[i][j]%2==0:

            b[i][j]=a[i][j]*k
        else:

            b[i][j]=a[i][j]*k**2
max=b[0][0]            
            
for i in range(len(b)):
    for j in range(len(b[0])) :
       if b[i][j]>max:
           max=b[i][j]
print("max no",max)               
print(b) 

for i in b:
    s=0
    for j in i:
        s+=j
    rowsum.append(s)
print("rowsum",rowsum)  

