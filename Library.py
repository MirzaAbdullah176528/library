from Book import Book
from Borrower import Borrower
from Librarian import Librarian

class Library:
    def __init__(self, name="The Library of Abdullah"):
        self.name = name
        self.books = {} 
        self.borrowers = {}
        self.librarians = {} # Store authorized librarians

    def add_librarian(self, name, lib_id, password):
        if lib_id not in self.librarians:
            new_lib = Librarian(name, lib_id, password)
            self.librarians[lib_id] = new_lib
            return True
        return False

    def check_librarian_credentials(self, lib_id, password):
        lib = self.librarians.get(lib_id)
        if lib and lib.verify_password(password):
            return lib
        return None

    def add_book(self, title, book_code, author):
        if book_code not in self.books:
            new_book = Book(title, book_code, author)
            self.books[book_code] = new_book
            return True
        return False

    def add_borrower(self, name, borrower_id, password):
        if borrower_id not in self.borrowers:
            new_borrower = Borrower(name, borrower_id, password)
            self.borrowers[borrower_id] = new_borrower
            return True
        return False

    def find_book(self, book_code):
        return self.books.get(book_code)

    def find_borrower(self, borrower_id):
        return self.borrowers.get(borrower_id)

    def lend_book(self, book_code, borrower_id, password):
        borrower = self.find_borrower(borrower_id)
        book = self.find_book(book_code)

        if not borrower:
            print("Error: Borrower not found.")
            return False
        
        # Security Check
        if not borrower.verify_password(password):
            print("Error: Incorrect Password!")
            return False

        if book:
            if not book.is_available:
                print(f"Error: Book '{book.title}' is already borrowed.")
                return False
            if not borrower.can_borrow_more():
                print(f"Error: {borrower.name} has reached the borrowing limit.")
                return False
            
            book.borrow_to(borrower.name)
            borrower.add_borrowed_book(book_code)
            print(f"Success: '{book.title}' lent to {borrower.name}.")
            return True
            
        print("Error: Book not found.")
        return False

    def return_book(self, book_code, borrower_id, password):
        borrower = self.find_borrower(borrower_id)
        book = self.find_book(book_code)

        if not borrower:
            print("Error: Borrower not found.")
            return False

        # Security Check
        if not borrower.verify_password(password):
            print("Error: Incorrect Password!")
            return False

        if book:
            if book_code in borrower.borrowed_books:
                book.return_book()
                borrower.remove_borrowed_book(book_code)
                print(f"Success: '{book.title}' returned by {borrower.name}.")
                return True
            else:
                print(f"Error: {borrower.name} does not have this book.")
                return False
                
        print("Error: Book not found.")
        return False

    def display_all_books(self):
        print(f"\n--- Books in {self.name} ---")
        if not self.books:
            print("No books in library.")
        for book in self.books.values():
            print(book)
    
    def display_all_borrowers(self):
        print(f"\n--- Registered Borrowers ---")
        if not self.borrowers:
            print("No borrowers registered.")
        for borrower in self.borrowers.values():
            print(borrower)