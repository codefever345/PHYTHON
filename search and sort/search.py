def liniarsearch(arr,target):
    for i in range(len(arr)-1):
        if arr[i]==target:
            return i
        
def binarysearch(arr,target):
    first=0
    last=len(arr)-1
    while first<last:
        midpoint=(first+last)//2
        if arr[midpoint]==target:
            return midpoint
        elif arr[midpoint]<target:
            first=midpoint+1
        else:
            last=midpoint-1
        


# arr=[2,4,3,7,8,5,6,10,45,]  
# print(liniarsearch(arr,10))    
arr=['a','b','c','d','e','f','g','h']
print(binarysearch(arr,'d'))