books = [
    {"title": "The Hobbit", "author": "Tolkien", "year": 1937},
    {"title": "The Lord of the Rings", "author": "Tolkien", "year": 1954},
    {"title": "Harry Potter and the Philosopher's Stone", "author": "Rowling", "year": 1997},
    {"title": "Harry Potter and the Chamber of Secrets", "author": "Rowling", "year": 1998},
    {"title": "Pride and Prejudice", "author": "Austen", "year": 1813},
]
#b
#1
l=[]
def author(books,target):
    for i in books:
        if i['author']==target:
            print(i)
        
#print(author(books,'Rowling'))   
def keyword(books,key):
    for i in books:
        if key.lower() in i['title'].lower():
            print(i)
#print(keyword(books,'harry'))  

def earlypublisher(books):
    earliest=books[0]
    for i in books:
        if i['year']<earliest['year']:
            earliest=i
    print(earliest)
print(earlypublisher(books))            
