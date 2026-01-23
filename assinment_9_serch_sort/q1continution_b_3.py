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
l=[]
min=50
max=100
for i in products:
    l.append(i['price'])
    
def sorts(l,target):
    for i in range(len(l)):
        minindex=i
        for j in range(i+1,len(l)):
            if l[minindex]>l[j]:
                minindex=j
        l[i],l[minindex]=l[minindex],l[i] 
    for i in products:
        if min<=i['price']<=max:
            
            print(i)   

     

    return l
print(sorts(l))