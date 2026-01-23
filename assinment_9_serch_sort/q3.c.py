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
#linear search
def selectionsort(t):
    for i in range(len(t)-1):
        minindex=i
        for j in range(i+1,len(t)):
           if t[minindex]['id']>t[j]['id']:
            minindex=j
        t[i],t[minindex]=t[minindex],t[i]
    return t
def duplicate(a):
    d=[]
    for i in range(len(a)-1):
        if a[i]['id']==a[i+1]['id']:
            d.append(a[i])
    return d
a=selectionsort(transactions)
print(duplicate(a))

#binary search:
def binarysearch(a,key,low):
   high=len(a)-1
   min=(high+low)//2
   while high>=low:
        if a[min]['id']==key:
            return min
        elif a[min]['id']>key:
            high=min-1
        else:
            low=min+1
def duplicatebinary(u):
    d=[]
    for i in range(len(u)-1):
        if binarysearch(u,u[i]['id'],i+1):
            d.append(u[i])
    return d            
u=a
print(duplicatebinary(u))        
       

      
   
   
