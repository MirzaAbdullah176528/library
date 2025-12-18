class Librarian:
    def __init__(self, name, lib_id, password):
        self.name = name
        self.lib_id = lib_id
        self.password = password

    def verify_password(self, input_password):
        return self.password == input_password

    # The Librarian performs the action ON the library
    def register_new_book(self, library_instance, title, code, author):
        return library_instance.add_book(title, code, author)

    def register_new_borrower(self, library_instance, name, b_id, password):
        return library_instance.add_borrower(name, b_id, password)