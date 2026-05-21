import os 
from datetime import datetime
BOOK_FILE="book.txt"
STUDENT_FILE="student.txt"
ISSUE_FILE="issued_book.txt"
class Library:
    def add_book(self):
        print("_____________ADD BOOk__________")
        book_id=input("enter book id: ")
        name=input("enter an book name: ")
        auther=input("enter an auther name: ")
        qty=input("enter an quantity: ")
        with open(BOOK_FILE,"a") as file:
            file.write(f"{book_id},{name},{auther},{qty}\n")
        print("Book Added Successfully")
    def view_book(self):
        print("________BOOK LIST____________")
        if not os.path.exists(BOOK_FILE):
            print("no books available")
            return
        with open(BOOK_FILE,"r") as file:
            books=file.readlines()
            if len(books)==0:
                print("books not available")
                return
            for book in books:
                data=book.strip().split(",")
                print(f"Book id:{data[0]}")
                print(f"Book name:{data[1]}")
                print(f"Book auther:{data[2]}")
                print(f"Book qty:{data[3]}")
    def search_book(self):
        print("________SEARCH  bOOK______________")   
        search=input("enter book id: ")
        found=False
        with open(BOOK_FILE,"r") as file:
            books=file.readlines()
            for book in books:
                data=book.strip().split(",")
                if search==data[0]:
                    found=True
                    print(f"Book id:{data[0]}")
                    print(f"Book name:{data[1]}")
                    print(f"Book auther:{data[2]}")
                    print(f"Book qty:{data[3]}")
        if not found:
            print("Book not found")
    def delete_book(self):
        print("________DELETE BOOK__________")
        delete_id=input("enter an book id: ")
        books=[]
        found=False
        with open(BOOK_FILE,"r") as file:
             books_r=file.readlines()
             for book in books_r:
                  data=book.strip().split(",")
                  if delete_id!=data[0]:
                      books.append(book)
                  else:
                      found=True
        with open(BOOK_FILE,"w") as file:
            file.writelines(books)
        if found:
            print("Book deleted successfully")
        else:
            print("book not found")
    def update_book(self):
        print("__________UPDATE BOOK___________")
        update_id=input("enter an id: ")
        books=[]
        found=False
        with open(BOOK_FILE,"r") as file:
            books_r=file.readlines()
            for book in books_r:
                data=book.strip().split(",")
                if update_id==data[0]:
                    found=True
                    print("enter book details")
                    name=input("enter an book name: ")
                    auther=input("enter an auther name: ")
                    qty=input("enter an quantity: ")
                    books.append(f"{update_id},{name},{auther},{qty}\n")

                else:
                    books.append(book)
        with open(BOOK_FILE,"w") as file:
             file.writelines(books)
        if found:
            print(" book updated successfully")
        else:
            print("book not found")
    def add_student(self):
        print("__________ADD STUDENT________")
        s_id=input("enter an student id:")
        s_name=input("enter an student name:")
        with open(STUDENT_FILE,"a") as file:
            file.write(f"{s_id},{s_name}\n")
            print("student added successfully")
    def issue_book(self):
        print("__________ISSUE BOOK____________")
        s_id=input("enter an student id:")
        book_id=input("enter book id: ")
        books=[]
        found=False
        with open(BOOK_FILE,"r") as file:
            books_r=file.readlines()
            for book in books_r:
                data=book.strip().split(",")
                if book_id==data[0]:
                    found=True
                    qty=int(data[3])
                    if qty>0:
                        qty-=1
                        print("book issued successfully")
                        issue_date=datetime.now().strftime("%d-%m-%Y")
                        with open(ISSUE_FILE,"a") as file:
                            file.write(f"{book_id},{s_id},{issue_date}\n")
                    else:
                        print("book is out of stock")
                    books.append(f"{data[0]},{data[1]},{data[2]},{qty}\n")
                else:
                    books.append(book)
        with open(BOOK_FILE,"w") as file:
            file.writelines(books)
        if not found:
            print("book not found")
    def return_book(self):
        print("__________RETURN BOOK_____________")
        book_id=input("enter book id: ")
        records=[]
        found=False
        with open(ISSUE_FILE,"r") as file:
            books=file.readlines()
            for book in books:
                data=book.strip().split(",")
                if book_id!=data[0]:
                    records.append(book)
                else:
                    found=True
                    issue_date = datetime.strptime(data[2], "%d-%m-%Y")
                    return_date=datetime.now()
                    days=(return_date-issue_date).days
                    fine=0
                    if days>7:
                        fine=(days-7)*5
                        print(f"return delay {days}")
                        print(f"fine ammount: {fine}")
        with open(ISSUE_FILE,"w") as file:
              file.writelines(records)
        if found:
            books_l=[]
            with open(BOOK_FILE,"r") as file:
                books_r=file.readlines()
                for book in books_r:
                   data=book.strip().split(",")
                   if data[0]==book_id:
                       qty=int(data[3])
                       qty+=1
                       books_l.append(f"{data[0]},{data[1]},{data[2]},{qty}\n")
                   else:
                       books_l.append(book)
            with open(BOOK_FILE,"w") as file:
                file.writelines(books_l)
            print("book returned successfully")
        else:
             print("issue record not form")




def Login():
    user_name="Tarak"
    password="12345"
    u_name=input("enter an user name:")
    pwd=input("enter an password:")
    if (user_name==u_name and password==pwd):
        print("login sucessfully")
        return True
    else:
        print("invalid credentials")
        return False


l=Library()
if Login():
    while True:
        print('''
              .........library management system 
              1.Add book
              2.view book
              3.search book
              4.update book
              5.delete book
              6.add student
              7.issue book
              8.return book
              9.exit
              ...............
              ''')
        choice=input("enter your choice: ")
        if choice=="1":
            l.add_book()
        elif choice=="2":
            l.view_book()
        elif choice=="3":
            l.search_book()
        elif choice=="4":
            l.update_book()
        elif choice=="5":
            l.delete_book()
        elif choice=="6":
            l.add_student()
        elif choice=="7":
            l.issue_book()
        elif choice=="8":
            l.return_book()
        elif choice=="9":
            print("thankyou")
            break
        else:
            print("invalid choice")