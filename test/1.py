sum=0
with open("test/int1",'r') as file:
    for line in file:
        line=line.strip()
        if line:
            sum+=int(line)
with open('test/int1','a') as file2:
    file2.write(f"\n{sum}")




            



