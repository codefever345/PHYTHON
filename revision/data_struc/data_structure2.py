# answer_key=input('enter answer').split()
# n=int(input("no of students"))
# mark=[]

# for i in range(n):
#     score=0
#     stuanswer=input('enter answer').split()
#     for j in range(len(answer_key)):
#         if answer_key[j]==stuanswer[j]:
#             score+=1
#     mark.append(score)
# print(mark)            


# species_data = [
#     ("Helicoradian", "Flora", ["Valley of Mo'ara", "Hallelujah Mountains"]),
#     ("Direhorse", "Fauna", ["Valley of Mo'ara"])
# ]
# speciscount={'Flora':0,'Fauna':0}
# for species,type,region in species_data:
#     if type in speciscount:
#         speciscount[type]+=1
# print(speciscount)        
# specificregion="Valley of Mo'ara"
# speci=[]        
# for species,type,region in species_data:
#     if specificregion in region:
#         speci.append(species)
# print("Species in", specificregion, ":", speci)        
# mregion={}
# nspecies=[]
# for species,type,region in species_data:
#     for j in region:
#         if j not in mregion:
#             mregion[j] = 1
#         else:
#             mregion[j] +=1
#     nspecies.append(species)
# count=len(nspecies)

# for i in mregion:
#     if mregion[i] == count:
#             print(i)


# armies = [
#     ("Kuntala Army", "Kumar Varma",
#      {"Infantry": 5000, "Cavalry": 2000, "Archers": 3000}),
    
#     ("Mahishmati Army", "Bhallaladeva",
#      {"Infantry": 8000, "Cavalry": 3000, "Archers": 4000})
# ]

# for army,commander,solders in armies:
#     totalstrenght=0
    
#     for i in solders.values():
#         totalstrenght+=i
        
#     print(commander,totalstrenght)
# max_calvery=0
# com_calvery=''
# for army,commander,solders in armies:
    
#     if solders['Cavalry']>max_calvery:
#             max_calvery=solders["Cavalry"]
#             com_calvery=army
# print(max_calvery,"belongs to",com_calvery) 
# max_infantry=0
# com_infantry=''
# for army,commander,solders in armies:
#     if solders['Infantry']>max_infantry :
#         max_infantry=solders["Infantry"]
#         com_infantry=army
# print(max_infantry,"belongs to",com_infantry)                      


experiments = [
    ("Microgravity Impact on Cells", "Biology", ["USA", "Russia"], 2018),
    ("Star Mapping", "Astronomy", ["Canada", "Japan", "USA"], 2019),
    ("Fluid Behavior", "Physics", ["Germany"], 2020),
    ("Galactic Composition", "Astronomy", ["Italy", "France", "Germany"], 2021)
]

search_country = "USA"
count_per_field={}
for experiment,study,country,year in experiments:
    if study not in count_per_field:
        count_per_field[study]=1
        
    else:
        count_per_field[study]+=1

print(count_per_field)        
        
      


# books = [
#     (1, "To Kill a Mockingbird", "Harper Lee", ["Fiction", "Classic"]),
#     (2, "1984", "George Orwell", ["Fiction", "Dystopian"]),
#     (3, "The Great Gatsby", "F. Scott Fitzgerald", ["Fiction", "Classic"]),
#     (4, "Brave New World", "Aldous Huxley", ["Fiction", "Dystopian"])
# ]

# borrowers = [
#     ("Alice", [1, 2]),
#     ("Bob", [3, 4])
# ]

# search_genre = "Dystopian"
# search_borrower = "Alice"
# l=[]

# for id,title,author,ganra in books:
    
#     if search_genre in ganra:
#         l.append(title)
# print("books in fiction",l)
# ids=[]
# for name,id in borrowers:
#     if name in search_borrower:
#         ids=id
#         for id,title,author,ganra in books:
#             if id in ids:
#                 print(title)
           

       


                        

          

