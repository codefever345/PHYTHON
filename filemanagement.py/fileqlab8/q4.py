with open('filemanagement.py/sample1.txt','r') as file:
    data=file.read()
with open ('filemanagement.py/sample2.txt','w') as file2:
    line=file2.write(file)


with open('filemanagement.py/sample1.txt','r') as file:
    with open('filemanagement.py/sample2.txt','w')as file2:
        for i in file:
            file2.write(i)
