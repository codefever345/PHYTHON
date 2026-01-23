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
#a

def sortamount(t):
    for i in range(len(t)-1):
        minindex=i
        for j in range(i+1,len(t)):
            if t[minindex]['amount']>t[j]['amount']:
                minindex=j
        t[i]['amount'],t[minindex]['amount']=t[minindex]['amount'],t[i]['amount']
    return t
#print(sortamount(transactions))

#b
def search(t):
    for i in t:
        if i['amount']>1000:
            
           print(i)
#print(search(transactions)) 

def sortid(u):
    for i in range(len(u)-1):
        minindex=i
        for j in range(i+1,len(u)):
            if u[minindex]['id']>u[j]['id']:
                minindex=j
        u[i],u[minindex]=u[minindex],u[i]
    return u
def id(u):
    d=[]
    for i in range(len(u)-1):
       
        if u[i]['id']==u[i+1]['id']:
         d.append(i) 
    return d  

    
sorted=sortid(transactions)
#print(sorted)
print(id(sorted))


