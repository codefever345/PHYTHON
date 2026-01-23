marks = {
    "Student 1": {"Subject 1": 78, "Subject 2": 82, "Subject 3": 91, "Subject 4": 66},
    "Student 2": {"Subject 1": 88, "Subject 2": 93, "Subject 3": 72, "Subject 4": 81},
    "Student 3": {"Subject 1": 64, "Subject 2": 73, "Subject 3": 86, "Subject 4": 90}
}
#avg mark of each student
#total
#avg mark per sub
#max mark  per subject

d={}
sum={}
maxval={}
for student,mark in marks.items():
    total=0
    for i in mark.values():
        total+=i
    avg=total/len(mark)
    d[student]={'total':total,'avg':avg}
    for subject,score in marks[student].items():
        if   subject not in sum:
            sum[subject]=score
        else:
            sum[subject]+=score
        if subject not in maxval:
            maxval[subject]=score
        elif score>maxval[subject]:
            maxval[subject]=score     




print(sum) 
print(d)
print(maxval)




    

           
  

           
      
            
     

# d={}
# total_mark_sub={}
# maxmark={}

# for student ,mark in marks.items():
#     total=0
#     for i in mark.values():
#         total+=i
#     avg=total/len(mark)
#     d[student]={'total':total,'avg':avg}
        
#     for subject,score in marks[student].items():
#         if subject not in total_mark_sub:
#             total_mark_sub[subject]=score
#         else:
#             total_mark_sub[subject]+=score
#         if subject not in maxmark:
#             maxmark[subject]=score
#         elif maxmark[subject]<score:
#             maxmark[subject]=score

# print(total_mark_sub)  
# print(maxmark)          
      

       