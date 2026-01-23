
#q1
# packet=list(map(int,input('enter num').split(',')))
# print(packet)    

# packets = [1001 , 1002 , 1003 , 1002 , 1004 , 1005 , 1001 , 1003 , 1002]
# def pack(a):
#     d={}
#     for i in a:
#         if i not in  d:
#             d[i]=1
#         else:
#             d[i]+=1
#     return d
# print(pack(packets))  

# q2
# login=list(input('enter name: ').split(','))
# authorized=set(input("enter name:").split(','))
# print(login)
# print(authorized)

# login_attempts = [ " alice " , " bob " , " eve " , " alice " , " mallory " , " frank " , " eve " ]
# # Set of authorized users
# authorized_users = { " alice " , " bob " , " frank " , " grace " }
# def q2(a,b):
#     s=set()
#     for i in a:
#         if i not in b:
#             s.add(i)

#     return s
# print(q2(login_attempts,authorized_users)) 
           

#q3
# log_data = [
#     ("08:30:01", "INFO", "Server started"),
#     ("08:30:05", "WARN", "Low disk space"),
#     ("08:31:10", "INFO", "User login"),
#     ("08:32:00", "ERROR", "Database connection failed"),
#     ("08:32:01", "INFO", "Retrying connection ..."),
#     ("08:33:00", "ERROR", "Authentication service timeout")
# ]
# def data(log_data):
#     for time,info,sattus in reversed (log_data):
#         if info=="ERROR":
#             return time
# print(data(log_data))      


# log_data = (
#     {"time": "08:30:01", "level": "INFO",  "message": "Server started"},
#     {"time": "08:30:05", "level": "WARN",  "message": "Low disk space"},
#     {"time": "08:31:10", "level": "INFO",  "message": "User login"},
#     {"time": "08:32:00", "level": "ERROR", "message": "Database connection failed"},
#     {"time": "08:32:01", "level": "INFO",  "message": "Retrying connection..."},
#     {"time": "08:33:00", "level": "ERROR", "message": "Authentication service timeout"},
# )
# for i in log_data:
#     if i['level']=='ERROR':
#         print(i['time'])


# log_data = {
#     "08:30:01": ("INFO",  "Server started"),
#     "08:30:05": ("WARN",  "Low disk space"),
#     "08:31:10": ("INFO",  "User login"),
#     "08:32:00": ("ERROR", "Database connection failed"),
#     "08:32:01": ("INFO",  "Retrying connection..."),
#     "08:33:00": ("ERROR", "Authentication service timeout"),
# }



# for key,(state,server) in log_data.items():
#     if state=='ERROR':
#         print(key)

# for key in reversed(log_data):
#     state,server=log_data[key]
#     if state=='ERROR':
#          print(key)       

# for time in log_data:
#     data=log_data[time]  #acessing the values from key(time)
#     state=data[0]#tuple indexing
#     info=data[1]
#     if state=='ERROR':
#         print(time)

# for key,data in log_data.items():
#     status=data[0]
#     message=data[1]
#     if status=='ERROR':
#         print(key)        
# b=int(input('enter no of rows'))
# a=0
# resolution=[]
# while a<b  :
#     t=tuple(map(int,input('enter num:').split(',')))
    
#     resolution.append(t)
#     a+=1
# print(resolution)
# resolutions = [
# (1920 , 1080) ,
# (1280 , 720) ,
# (2560 , 1440)
# ]
# factor = 0.5
# l=[]
# for i,j  in resolutions:
#         a=i*0.5
#         b=j*0.5
#         c=(a,b)
#         l.append(c)
# print(l)        
    
# visited = {
#     'http://example.com',
#     'http://google.com',
#     'http://test.com'
# }

# new_links = [
#     'http://google.com',
#     'http://python.org',
#     'http://example.com/about',
#     'http://test.com'
# ] 
# new=set(new_links)-visited
# upvisited=set(new_links) | visited#c=set(new_links).union(visited)
# print(upvisited,len(new))


files = [
" script . py " ,
" notes . txt " ,
" data . csv " ,
" main . py " ,
" image . png " ,
" list . txt "
]
d={}
e=[]
n=[]
for i in files:
    
    name,ext=i.split('.')
    n.append(name)
    e.append(ext)
    for j in e:
        if j not in d:
            d[j]=[]
        d[j].append(e)


    # if ext not in d:
    #     d[ext]=[]
    # d[ext].append(name)
print(d)        
   

# def grade(name):
#     d={}
#     entries = [
#     {'name': 'Alice',   'score': 85},
#     {'name': 'Bob',     'score': 90},
#     {'name': 'Alice',   'score': 92},
#     {'name': 'Charlie', 'score': 78},
#     {'name': 'Bob',     'score': 88},
#     {'name': 'Alice',   'score': 81}
# ]
#     for i in entries:
        
#         name=i['name']
#         score=i['score']
#         if name not in d:
#                     d[name]=[]
#         d[name].append(score)
#     return d   
# print(grade('Alice'))             



# scores = {
#     'Alice': 258,
#     'Bob': 178,
#     'Charlie': 312,
#     'Diana': 199
# }
# p={}
# f={}
# for key,val in scores.items():
#     if val>=200:
#         p[key]=val
#     elif val<200:
#         f[key]=val
# print(p)
# print(f)        


employees = {
    'Ravi': 45000,
    'Anita': 62000,
    'Suresh': 38000,
    'Meena': 54000,
    'Kiran': 29000,
    'Divya': 61000
}
salary_group={
    'low_salary':{},
    'mid_salary':{},
    'high_salary':{}
}
for key,val in employees.items():
    if val<40000:
        salary_group['low_salary'][key]=val
    elif 40000<=val<=60000:
        salary_group['mid_salary'][key]=val
    else:
        salary_group['high_salary'][key]=val    
print(salary_group)



