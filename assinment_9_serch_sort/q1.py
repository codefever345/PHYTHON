products = [
    {"id": 101, "name": "Laptop", "price": 900, "stock": 12},
    {"id": 205, "name": "Keyboard", "price": 25, "stock": 85},
    {"id": 150, "name": "Monitor", "price": 180, "stock": 30},
    {"id": 301, "name": "Mouse", "price": 15, "stock": 120},
    {"id": 302, "name": "USB Cable", "price": 8, "stock": 200},
    {"id": 303, "name": "Webcam", "price": 60, "stock": 40},
    {"id": 304, "name": "Headphones", "price": 45, "stock": 70},
    {"id": 305, "name": "External Hard Drive", "price": 110, "stock": 25},
    {"id": 306, "name": "Pen Drive", "price": 20, "stock": 150},
    {"id": 307, "name": "Printer", "price": 220, "stock": 10},
    {"id": 308, "name": "Router", "price": 95, "stock": 35},
    {"id": 309, "name": "Power Bank", "price": 40, "stock": 90}
]
#   look at q3 in same file it is intended to
l=[]
for i in products:
    l.append(i['price'])
    
def sort(l):
    
    for i in range (len(l)-1):
        swap=False
        for j in range(len(l)-1-i):
            if l[j]>l[j+1]:
                swap=True
                l[j],l[j+1]=l[j+1],l[j]
        if swap==False:
            return l
#print(sort(l))

def sorts(l):
    for i in range(len(l)):
        minindex=i
        for j in range(i+1,len(l)):
            if l[minindex]>l[j]:
                minindex=j
        l[i],l[minindex]=l[minindex],l[i]  
    return l
#print(sorts(l))

def sortin(l):
    for i in range(1,len(l)):
        key=l[i]
        j=i-1
        while j>=0 and l[j]>key:
            l[j+1]=l[j]
            j-=1
        l[j+1]=key
    return l
print(sortin(l))   

#by stock
k=[]
for i in products:
    k.append(i['stock'])

def sortsel(k):
    for i in range(len(k)-1):
        minindex=i
        for j in range(i+1,len(k)):
            if k[minindex]<k[j]:
                minindex=j
        k[i],k[minindex]=k[minindex],k[i]
    return k
print(sortsel(k)) 

#by name
f=[]
for i in products:
    f.append(i['name'])
def sortname(f):
    for i in range(len(f)-1):
        minindex=i
        for j in range(i+1,len(f)):
            if f[minindex]>f[j]:
                minindex=j
        f[i],f[minindex]=f[minindex],f[i]
   
    return f
print(sortname(f))



s=[]
for i in products:
    s.append(i['id'])
def sortid(s,target):
    for i in range(len(s)-1):
        minindex=i
        for j in range(i+1,len(s)):
            if s[minindex]>s[j]:
                minindex=j
        s[i],s[minindex]=s[minindex],s[i]
    first=0
    last=len(s)-1
    while first<last:
        middle=(first+last)//2 
        if s[middle]==target:
            return middle
        elif s[middle]<target:
            first=middle+1
        else:
            last=middle-1
print(sortid(s,303))  



               




           




          





   
    