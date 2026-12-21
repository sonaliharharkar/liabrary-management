books = []

def add_book():
    book_id = input("Enter Book ID: ")
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    book = {"id": book_id, "name": name, "author": author}
    books.append(book)

    print("Book Added Successfully!")

def display_books():
    if len(books) == 0:
        print("No Books Available")
    else:
        print("\nAvailable Books:")
        for book in books:
            print("Book ID:", book["id"])
            print("Book:", book["name"])
            print("Author:", book["author"])
            print("-------------------")

def issue_book():
    book_id = input("Enter Book ID to Issue: ")

    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            print("Book Issued Successfully!")
            return

    print("Book Not Available!")

def return_book():
    book_id = input("Enter Book ID: ")
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    book = {"id": book_id, "name": name, "author": author}
    books.append(book)

    print("Book Returned Successfully!")

while True:
    print("\n--- Library Management System ---")
    print("1. ID")
    print("2. Add Book")
    print("3. Display Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == '1':
        add_book()
    elif choice == '2':
        display_books()
    elif choice == '3':
        issue_book()
    elif choice == '4':
        return_book()
    elif choice == '5':
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")
   