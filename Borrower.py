class Borrower:
    def __init__(self, name, borrower_id, password):
        self.name = name
        self.borrower_id = borrower_id
        self.password = password  # New password field
        self.borrowed_books = []
        self.max_books = 5

    def __str__(self):
        return f"ID: {self.borrower_id} | Name: {self.name} | Books: {len(self.borrowed_books)}"

    def verify_password(self, input_password):
        return self.password == input_password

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