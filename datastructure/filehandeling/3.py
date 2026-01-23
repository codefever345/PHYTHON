with open('sample.txt','r') as file:
    c=0
    for data in file:
        print(data)
        c+=1
        if c==5:
            break
