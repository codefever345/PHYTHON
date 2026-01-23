# a=[[5,4],[4,3]]
# b=[[3,5],[6,7]]
# result=[[0,0],[0,0]]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         result[i][j]+=a[i][j]+b[i][j]
# print(result)        

k = 2

a = [
    [5, 4, 3],
    [2, 7, 6],
    [1, 8, 9]
]

b = [
    [1, 6, 5],
    [4, 3, 2],
    [9, 1, 7]
]
result= [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

s=0
maxval=result[0][0]
for i in range(len(a)):
    for j in range(len(a[0])):
        temp=a[i][j]+b[i][j]
        if temp%2==0:
            result[i][j]=temp*k
        else:
            result[i][j]=temp*k**2
        if i==j:
            s+=result[i][j] 
        if maxval<result[i][j]:
            maxval=result[i][j]


print(result)  
print(s)
print(maxval)          



 



 



