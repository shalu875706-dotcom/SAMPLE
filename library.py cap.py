#library managment system 
#database
Books = []
Issued_Books = []
def Add_Book():
    name = input('Enter the Book Name: ')
    Books.append(name)
    print(name,'is added')
def Show_Books():
    if len(Books) == 0:
        print('Books are not available')
    else:
        print("Available Books")
        for Book in Books:
            print(Book)
    print('___________________')
def Issue_Book():
    if len(Books) != 0:
        Show_Books()
    name = input('Enter the Book Name')
    if name in Books:
        Books.remove(name)
        Issued_Books.append(name)
        print(name,'Book Issued')
    else:
        print(name,'is not available')
def Return_Book():
    name = input('Enter Book name You Want to return ')
    if name in Issued_Books:
        Issued_Books.remove(name)
        Books.append(name)
        print(name,'book retuened')
    else:
        print(name,'Book was not Issued')
def library():
    while True:
        print('\n menu')
        print('1. Add Book')
        print('2. Show Books')
        print('3. Issue Book')
        print('4. Return Book')
        print('5. Exit')
        choice = int(input('\n Enter Your Choice: '))
        if choice == 1:
            Add_Book()
        elif choice == 2:
            Show_Books()
        elif choice == 3:
            Issue_Book()
        elif choice == 4:
            Return_Book()
        elif choice == 5:
            print('Thank You!')
            break
        else:
            print('Invalid Choice')

library()
