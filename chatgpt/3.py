# student = {
#     "roll": 101,
#     "marks": (78, 85, 90)
# }
# s=0
# for j in student['marks']:
#         s+=j
# print(s/len(student['marks']))


# info = {
#     "x": (1, 2, 3),
#     "y": (4, 5, 6)
# }
# print(info['y'])


# prices = {
#     "apple": (100, 5),
#     "banana": (40, 10)
# }
# # total={}
# # for name,(val,quantity) in prices.items():
# #         total[name]=val*quantity
# # print(total)  

# total={}
# for item in prices:
#         quantity=prices[item][0]
#         price=prices[item][1]
#         total[item]=price*quantity
# print(total)        
# print(quantity)       


# records = {
#     "Ravi": (45, 60, 75),
#     "Anita": (80, 70, 90)
# }
# for item,mark in records.items():
#     maxi=0
#     for i in mark:
#         if maxi<i:
#             maxi=i
#     records[item]=maxi

# print(records)   


# for items in records:
#     s=0
#     mark=records[items]
#     for i in mark:
#         s+=i
#         records[items]=s
# print(records)        

#Level 3: Updating tuples
scores = {
    "Math": (80, 70),
    "Science": (85, 90)
}
# for i in scores:
#     a=scores[i][0]+5
#     b=scores[i][1]+5
#     scores[i]=(a,b)  
# print(scores)    
# for subject,mark in scores.items():
#     scores[subject]=(mark[0]+5,mark[1]+5)
# print(scores) 



# employees = {
#     101: ("Ravi", 30000),
#     102: ("Anita", 45000)
# }
# for emp in employees:
#     name,salary=employees[emp]
#     sal=salary*10/100
#     employees[emp]=(name,sal+salary)
# print(employees)    

# for id,(name,salary) in employees.items():
#     sal=salary*10/100
#     employees[id]=(name,salary+sal)
# print(employees)    

data = {
    "A": (1, 2),
    "B": (3, 4),
    "C": (5, 6)
}
# l=[]
# even=[]
# for letter in data:
#     l.append(data[letter][0])
#     l.append(data[letter][1])
# for i in l:
#         if i%2==0:
#             even.append(i)
# print(even) 

# even=[]
# for i in data.values():
#      for j in i:
#           if j%2==0:
#               even.append(j)
# print(even)              



# marks = {
#     "Alice": (78, 82),
#     "Bob": (35, 40),
#     "Charlie": (90, 88)
# }
# d={}
# for name,(m1,m2) in marks.items():
#     if m1>=40 and m2>=40:
#         d[name]='pass'
#     else:
#         d[name]='fail'
# print(d)
             


# inventory = {
#     "Pen": (50, 5),
#     "Notebook": (20, 10),
#     "Pencil": (100, 2)
# }
# maxval=0
# maxitem=None
# for name,(price,quantity) in inventory.items():
#     a=price*quantity
#     if a>maxval:
#         maxval=a
#         maxitem=name
# print(maxitem,inventory[maxitem])    

data = {
    "A": (1, 2, 3),
    "B": (4, 5),
    "C": (6,)
}

for letter,num in data.items():
    s=0
    for i in num :
        if len(num)>1:
            s+=i
            data[letter]=(s)
        else:
            data[letter]=(i)
print(data)            

