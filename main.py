from Library import Library

def main():
    # Initialize Library
    my_library = Library("City Central Library")

    # --- SETUP INITIAL DATA ---
    
    # 1. Add a Librarian (The Admin)
    # Default Credentials -> ID: LIB01, Pass: admin123
    my_library.add_librarian("Super Admin", "LIB01", "admin123")

    # 2. Add Books
    my_library.add_book("1984", "B001", "George Orwell")
    my_library.add_book("The Hobbit", "B002", "J.R.R. Tolkien")
    my_library.add_book("Python Basics", "B003", "John Doe")
    my_library.add_book("Harry Potter 1", "B004", "J.K. Rowling")
    my_library.add_book("Clean Code", "B005", "Robert Martin")
    my_library.add_book("The Alchemist", "B006", "Paulo Coelho")

    # 3. Add Borrowers (With Passwords)
    # User 1 -> ID: U001, Pass: 1234
    my_library.add_borrower("Abdullah", "U001", "1234") 
    # User 2 -> ID: U002, Pass: 5678
    my_library.add_borrower("Hassan", "U002", "5678")
    # User 3 -> ID: U003, Pass: pass
    my_library.add_borrower("Alyan", "U003", "pass")

    while True:
        print("\n" + "="*40)
        print("      LIBRARY MENU")
        print("="*40)
        print("1. Show All Books")
        print("2. Show All Borrowers")
        print("   --- LIBRARIAN ONLY ---")
        print("3. Add New Book")
        print("4. Register New Borrower")
        print("   --- BORROWER AREA ---")
        print("5. Lend Book (Login Required)")
        print("6. Return Book (Login Required)")
        print("7. Exit")
        print("="*40)

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            my_library.display_all_books()

        elif choice == '2':
            my_library.display_all_borrowers()

        elif choice == '3':
            print("\n[LIBRARIAN ACCESS REQUIRED]")
            l_id = input("Librarian ID: ")
            l_pass = input("Password: ")
            
            librarian = my_library.check_librarian_credentials(l_id, l_pass)
            if librarian:
                print(f"Welcome, {librarian.name}!")
                title = input("Enter New Book Title: ")
                code = input("Enter New Book Code: ")
                author = input("Enter Author Name: ")
                
                # Librarian performs the action
                if librarian.register_new_book(my_library, title, code, author):
                    print("Book added successfully!")
                else:
                    print("Error: Book code already exists.")
            else:
                print("Access Denied: Invalid credentials.")

        elif choice == '4':
            print("\n[LIBRARIAN ACCESS REQUIRED]")
            l_id = input("Librarian ID: ")
            l_pass = input("Password: ")
            
            librarian = my_library.check_librarian_credentials(l_id, l_pass)
            if librarian:
                print(f"Welcome, {librarian.name}!")
                name = input("Enter New Borrower Name: ")
                b_id = input("Enter New Borrower ID: ")
                b_pass = input("Set Borrower Password: ")
                
                if librarian.register_new_borrower(my_library, name, b_id, b_pass):
                    print("Borrower registered successfully!")
                else:
                    print("Error: Borrower ID already exists.")
            else:
                print("Access Denied: Invalid credentials.")

        elif choice == '5':
            print("\n[BORROWER LOGIN]")
            b_id = input("Enter Your ID: ")
            b_pass = input("Enter Your Password: ")
            code = input("Enter Book Code to Borrow: ")
            
            # Library handles auth internally for lending
            my_library.lend_book(code, b_id, b_pass)

        elif choice == '6':
            print("\n[BORROWER LOGIN]")
            b_id = input("Enter Your ID: ")
            b_pass = input("Enter Your Password: ")
            code = input("Enter Book Code to Return: ")
            
            my_library.return_book(code, b_id, b_pass)

        elif choice == '7':
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()