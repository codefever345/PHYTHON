# def isprime(num):
#     result = False
#     count = 0
#     for k in range(1, num+1):
#         if(num%k==0):
#             # print(k, " is a factor of ", num)
#             count+=1
#     if(count==2):
#         # print(count)
#         result =True
#     return result

# n=315
# for i in range(1,n+1):
#     if n%i==0:
#         # print("Factor: ", i)
#         if isprime(i):
#             print(i)        

n=315
def isprime(i):
    for i in range(1,315):
        result=False
        c=0
        if n%i==0:
            c+=1
            if c==2:
                result=True
        return result
for i in range(1,n):
    if n%i==0:
        isprime(i)
        print(i)

