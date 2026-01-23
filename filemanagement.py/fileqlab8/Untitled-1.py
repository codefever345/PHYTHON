def binarysort(lists,target):
    first=0
    last=len(lists)-1
    while first<last:
        midpoint=(first+last)//2
        if lists[midpoint]==target:
            return midpoint
        if lists[midpoint]<target:
            first=midpoint+1
        else:
            last=midpoint-1
    return None
print(binarysort([1,2,3,4,5,6,7,8,9,1,11,12,13,14,15],14))