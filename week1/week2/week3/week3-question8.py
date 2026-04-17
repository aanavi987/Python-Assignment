"""
Program: Basic Library Management System

Description:
This program demonstrates a simple library system using OOP.
It allows users to:
    - Borrow a book
    - Return a book
    - Search for a book

Books are stored in a text file and loaded into the system.
It also includes file handling and exception handling.
"""


# LIBRARY CLASS


class Library:
    """
    Class to manage library operations.
    """

    def __init__(self):
        # Load books from file or create default list if file not found
        try:
            with open("books.txt", "r") as f:
                self.books = f.read().splitlines()
        except FileNotFoundError:
            self.books = ["Python", "Math", "Science"]

    
    # BORROW BOOK
    

    def borrow(self, book):
        if book in self.books:
            self.books.remove(book)
            print("Borrowed:", book)
        else:
            print("Book not available")

    
    # RETURN BOOK
    

    def return_book(self, book):
        self.books.append(book)
        print("Returned:", book)

    
    # SEARCH BOOK
    

    def search(self, book):
        if book in self.books:
            print("Book Found")
        else:
            print("Book Not Found")



# OBJECT CREATION


lib = Library()


# MENU SYSTEM


while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Borrow Book")
    print("2. Return Book")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            book = input("Enter book name: ")
            lib.borrow(book)

        elif choice == "2":
            book = input("Enter book name: ")
            lib.return_book(book)

        elif choice == "3":
            book = input("Enter book name: ")
            lib.search(book)

        elif choice == "4":
            # Save books back to file before exit
            with open("books.txt", "w") as f:
                for b in lib.books:
                    f.write(b + "\n")
            print("Exiting system...")
            break

        else:
            print("Invalid choice")

    except Exception as e:
        print("Error:", e)