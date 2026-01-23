def bubblesort(arr):
    
    for i in range(0,len(arr)-1):
        for j in range(0,len(arr)-i-1):
            swapped=False
            if arr[j]>arr[j+1]:
                swapped=True
                arr[j],arr[j+1]=arr[j+1],arr[j]
        if swapped==False:
            return arr
print(bubblesort([4,5,9,2,8,77,3,84,8,2]))            
            

def selectionsort(arr):
    for i in range(len(arr)-1):
        minindex=i
        for j in range(i+1,len(arr)):
            if arr[minindex]>arr[j]:
              minindex=j
        arr[i],arr[minindex]=arr[minindex],arr[i]
    return arr            

print(selectionsort([4,5,9,2,8,77,3,84,8,2]))    


def insertionsort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr   

print(insertionsort([4,5,9,2,8,77,3,84,8,2]))




  