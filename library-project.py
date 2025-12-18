class Book: 
    def __init__(self, title, book_code, author):  
        self.title = title  
        self.book_code = book_code  
        self.author = author  
        self.is_available = True  
        self.borrowed_by = None 
    
    def __str__(self):
        status = "Available" if self.is_available else "Not Available"  
        return f"{self.title} ({self.book_code}) - {status}"

    def borrow_to(self, borrower_name):  
        if self.is_available:
            self.is_available = False 
            self.borrowed_by = borrower_name
            return True
        return False
    
    def return_book(self):  
        self.is_available = True  
        self.borrowed_by = None
        return True


class Borrower:
    def __init__(self, name, borrower_id):
        self.name = name
        self.borrower_id = borrower_id
        self.borrowed_books = []
        self.max_books = 5
    
    def __str__(self):
        return f"Borrower: {self.name} (ID: {self.borrower_id}) - Books: {len(self.borrowed_books)}"
    
    def can_borrow_more(self):
        return len(self.borrowed_books) < self.max_books
    
    def add_borrowed_book(self, book_code):
        if self.can_borrow_more():
            self.borrowed_books.append(book_code)
            return True
        return False
    
    def remove_borrowed_book(self, book_code):
        if book_code in self.borrowed_books:
            self.borrowed_books.remove(book_code)
            return True
        return False
    

class Library:
    def __init__(self, name="The Library of Abdullah"):
        self.name = name
        self.books = {}
        self.borrowers = {}

    def add_book(self, title, book_code, author):
        if book_code not in self.books:
            new_book = Book(title, book_code, author)
            self.books[book_code] = new_book
            return True
        return False
    
    def add_borrower(self, name, borrower_id):
        if borrower_id not in self.borrowers:
            new_borrower = Borrower(name, borrower_id)
            self.borrowers[borrower_id] = new_borrower
            return True
        return False
    
    def find_book(self, book_code):
        return self.books.get(book_code, None)
    
    def find_borrower(self, borrower_id):
        return self.borrowers.get(borrower_id, None)
    
    def lend_book(self, book_code, borrower_id):
        book = self.find_book(book_code)
        borrower = self.find_borrower(borrower_id)
        
        if book and borrower and book.is_available:
            if borrower.can_borrow_more():
                book.borrow_to(borrower.name)
                borrower.add_borrowed_book(book_code)
                return True
        return False
    
    def return_book(self, book_code, borrower_id):
        book = self.find_book(book_code)
        borrower = self.find_borrower(borrower_id)
        
        
        if book and borrower and not book.is_available:
            book.return_book()
            borrower.remove_borrowed_book(book_code)
            return True
        return False
    
    def display_all_books(self):
        for book in self.books.values():
            print(book)
    
    def display_all_borrowers(self):
        for borrower in self.borrowers.values():
            print(borrower)




