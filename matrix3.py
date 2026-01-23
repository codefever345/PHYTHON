a=[[2,3],[4,5],[6,7]]
result=[[0,0,0],[0,0,0]]
for i in range(len(a)):
    for j in range(len(a[0])):
        result[j][i]=a[i][j]
print(result)
