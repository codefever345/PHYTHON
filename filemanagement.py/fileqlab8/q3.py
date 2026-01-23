with open('filemanagement.py/sample1.txt','r') as file:
    c=0
    for i in file :
        print(i)
        c+=1
        if c>5:
            break
        
    

