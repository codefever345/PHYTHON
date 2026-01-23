with open('test/int5','r') as file:
    for line in file:
        num=map(int,line.split(','))
        for i in num:
            if i%2==0:
                with open('test/even','a') as file2:
                    file2.write(f"{i}\n")
            else:
                with open('test/odd','a') as file3:
                    file3.write(f"{i}\n")

