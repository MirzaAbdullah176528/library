class Book:
    def __init__(self, title, book_code, author):
        self.title = title
        self.book_code = book_code
        self.author = author
        self.is_available = True
        self.borrowed_by = None

    def __str__(self):
        status = "Available" if self.is_available else f"Borrowed by {self.borrowed_by}"
        return f"[{self.book_code}] {self.title} by {self.author} - {status}"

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