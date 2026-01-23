transactions = [
    {"id": 1, "amount": 2000, "location": "NY"},
    {"id": 2, "amount": 500, "location": "CA"},
    {"id": 3, "amount": 1200, "location": "TX"},
    {"id": 4, "amount": 3000, "location": "NY"},
    {"id": 5, "amount": 750, "location": "FL"},
    {"id": 6, "amount": 1800, "location": "CA"},
    {"id": 7, "amount": 400, "location": "TX"},
    {"id": 8, "amount": 2500, "location": "NY"},
    {"id": 9, "amount": 950, "location": "FL"},
    {"id": 10, "amount": 1100, "location": "CA"},

    # duplicate IDs (for part c)
    {"id": 3, "amount": 1200, "location": "TX"},
    {"id": 6, "amount": 1800, "location": "CA"},
]
def selectionsort(a):
    for i in range(len(a)-1):
        minindex=i
        for j in range (i+1,len(a)):
            if a[minindex]['id']>a[j]['id']:
                minindex=j
        a[i],a[minindex] =a[minindex],a[i]
    return a

def binaryserch(u,key,low):
    high=len(u)-1
    
    while low<=high:
        mid=(high+low)//2
        if u[mid]['id']==key:
            return mid
        elif u[mid]['id']>key:
            high=mid-1
        else:
            low=mid+1

def dupli(a):
    d=[]
    for i in range(len(a)-1):
       if  binaryserch(a,a[i]['id'],i+1):
           d.append(a[i])
    return d
a=selectionsort(transactions)
u=a
print(dupli(a))


