tot=0
with open("test/int3",'r') as file:
        
            num=map(int,file.read().split(','))
            for i in num:
                tot+=i
with open('test/int3','a') as file2:
    file2.write(f",{tot}")
                







#to acess each line
tot=0
with open("test/int3",'r') as file:
        for line in file:
            num=map(int,line.split(','))
            for i in num:
                tot+=i
with open('test/int3','a') as file2:
    file2.write(f",{tot}")
                