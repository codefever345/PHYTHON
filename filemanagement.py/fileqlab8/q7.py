with open('filemanagement.py/sample1.txt','r') as file:
    even=[]
    odd=[]
    data=
    for i in file:
        if i%2==0:
            even.append(i)
        else:
            odd.append(i)
    print(even)
    print(odd)            
    