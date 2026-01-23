with open('sample.txt','r') as file:
    data=file.readlines()
    for i in data:
        print(i.strip())