with open('filemanagement.py/integer.txt','r') as file:
    data = map(int(file.read().split(',')))
    c=0
    for i in data :
        c+=i 
    

print(data)

