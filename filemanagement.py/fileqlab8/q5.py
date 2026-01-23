with open('filemanagement.py/sample1.txt','r') as file:
    c=0
    for i in file:
        for j in i:
            c+=1
    print(c)

with open('filemanagement.py/sample1.txt','r') as file: 
    data=file.read()
    print(len(data))

with open('filemanagement.py/sample1.txt','r') as file:
    c=0
    for i in file:
        c+=len(i)
        
    print(c)    