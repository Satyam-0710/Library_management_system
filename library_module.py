from mysql.connector import *
library = connect(
    host= "localhost",
    user= "root",
    password= "Satyam_0710",
    database= "LIBRARY"
)
cursor = library.cursor()

def display_all():

    query = '''SELECT Book_ID , Book_name , GENRE FROM BOOKS'''
    cursor.execute(query)
    results = cursor.fetchall()
    
    print(f"{len(results)} matches found")
    print("ID |  BOOK NAME"+(" "*35)+" |  GENRE")
    print("-" * 80)
    for result in results :

        for i in (0,1,2):

            if i == 0:
                print(result[i],end= (3 - len(str(result[0])))*" "+"|  " )
            if i == 1:
                print(result[i],end= (45 - len(str(result[1])))*" "+"|  ")
            if i == 2:
                print(result[i])

def availability(book_id):
    
    query = "SELECT Status FROM BOOKS WHERE Book_ID = %s"
    cursor.execute(query, (book_id,))

    result = cursor.fetchone()

    if result:
        return result[0]
    return "NOT FOUND"


def search():
    Book_ID = int(input("Enter the book id of the book you want to borrow: "))
    query = """SELECT BOOK_NAME FROM BOOKS WHERE BOOK_ID = %s"""

    cursor.execute(query,(Book_ID,))  
    result = cursor.fetchone()

    status = availability(Book_ID)

    if not result:
        print("This book does not belong to the library.")
        return
    
    if status == "AVAILABLE":
        print(f"The book \"{result[0]}\" is available to be issued .")
        
    elif status  == "TAKEN" :
        print(f"The book \"{result[0]}\"  is already borrowed by someone else .")
        
def borrow():
    Book_ID = int(input("Enter the book id of the book you want to borrow: "))
    query = """SELECT BOOK_NAME FROM BOOKS WHERE BOOK_ID = %s"""

    cursor.execute(query,(Book_ID,))  
    result = cursor.fetchone()

    status = availability(Book_ID)
    
    if not result:
        print("Book not found.")
        return
    if status == "AVAILABLE":
        print(f"The book \"{result[0]}\" is available , and is given to you.")
        query = """UPDATE BOOKS 
            SET STATUS = "TAKEN"
            WHERE BOOK_ID = %s"""
        cursor.execute(query,(Book_ID,))
        library.commit()

    elif status == "TAKEN" :
        print(f"The book \"{result[0]}\" is already borrowed by someone else. Better luck next time!!")

def returnbook():
    Book_ID = int(input("Enter the book id of the book you want to return: "))
    status = availability(Book_ID)

    if status == "TAKEN":
        print("Book returned successfully. ")
        query = """UPDATE BOOKS 
        SET STATUS = "AVAILABLE"
        WHERE BOOK_ID = %s"""
        
        cursor.execute(query,(Book_ID,))
        library.commit()
        
    elif status == "AVAILABLE" :
        print("This book is already in the library.")
    else:
        print("This book does not belong to the library.")

def addbooks():

    num = int(input("Enter the number of books you want to add: "))
    for i in range(1,num+1):
        query = '''INSERT INTO BOOKS(BOOK_NAME,GENRE)
        VALUES ( %s , %s)'''
        name = input(f"Enter the name of book {i}: ")
        genre = input(f"Enter the genre of book {i}: ")
        c = (name,genre)
        cursor.execute(query,c)
    library.commit()

def looping():
    print("\n1.Display all Books\n2.Search for Books (by BOOK ID)\n3.Borrow books from the library\n4.Return issued books\n5.Add new books")
    print("6.Search for Books (by a part of the title)\n7.Display all genre names available \n8.Search books by genre \n9.Exit library database ")
    n = int(input("\nEnter the \"number corresponding to your choice\": "))
    return n

def display_genre():
    query = """SELECT DISTINCT genre FROM BOOKS"""
    cursor.execute(query)  
    result = cursor.fetchall()

    print(f"{len(result)} genre(s) found.")
    for i in result:
        print(i[0])

def search_by_genre():

    query = """SELECT Book_ID , Book_name FROM BOOKS WHERE GENRE = %s"""
    genre = (input("Enter the name of the genre you want: "),)

    cursor.execute(query,genre)
    books = cursor.fetchall()
    if not books:
        print("No books found in this genre.")
        return
    print(f"{len(books)} books found.")

    print("ID |  BOOK NAME")
    print("-" * 56)




    for i in books:

        for j in(0,1):
            print(i[j],end= (3 - len(str(i[0])))*" ")
            if j == 0 :
                print("|  ", end = "")
        print("")

def match():
    title = input("Enter the part of the title you want to search by: ").upper()
    query = """SELECT Book_ID , Book_name FROM BOOKS WHERE BOOK_name LIKE %s"""

    t_itle = "%"+title+"%"
    cursor.execute(query,(t_itle,)) 

    result = cursor.fetchall()

    if result:
        print("Match(es) found.")
        print(f"{len(result)} matches found.")
        print("ID |  BOOK NAME")
        print("-" * 56)
        for i in result:

            for j in(0,1):

                print(i[j],end= (3 - len(str(i[0])))*" ")
                if j == 0 :
                    print("|  ", end = "")
            print("")  
        return
    print("No matches found.")





# a = list(map(str.strip, input("Enter genre : ").upper().split(",")))
# b = list(map(str.strip, input("Enter books : ").upper().split(",")))
# query ='''UPDATE BOOKS  
#     SET GENRE = %s,BOOK_NAME = %s WHERE book_id = %s '''
# for i in range(1,len(a)+1):
#     cursor.execute(query,(a[i-1],b[i-1],i))
# library.commit()
# print("worked")   