tot=0
with open("test/int2",'r') as file:
    num=map(int,file.read().split())
    for i in num:
        tot+=i
with open("test/int2",'a') as file2:
    file2.write(f" {tot}")    

