products = [
    {"id": 101, "name": "Laptop", "price": 900, "stock": 12},
    {"id": 205, "name": "Keyboard", "price": 25, "stock": 85},
    {"id": 150, "name": "Monitor", "price": 180, "stock": 30},
    
]
def linser(products,target):
    for i  in products:
        if i['id']==target:
            return target


def binser(product,target):
    first=0
    last=len(product['id'])-1
    while first<last:
        midpoint=(first+last)//2
        if product[midpoint]['id']==target:
            return target
        if product[midpoint]['id']<last:
            first=midpoint+1
        else:
            last=midpoint-1
    return None
print(linser(products,205))
print(binser(products,205))
    
        