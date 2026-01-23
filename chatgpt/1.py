a='baloon'
def fre(a):
    d=list(a)
    f=dict()
    
    for i in d :
        if i not in f:
            f[i]=1
        else:
            f[i]+=1
    for item,val in f.items():
        print(item,val,end='')        
    return f
print(fre('baloon'))   

#Write a function that accepts a string and returns another string where each character's frequency is appended beside it.
#Example: "balloon" → "b1a1l2o2n1"