class Library:
    def __init__(self):
        self.books = ['python','java','sql']

    def available_books(self):
        print("Available books are : ",self.books)

    def wanted_book(self,book):
        if book in self.books:
            self.books.remove(book)
            print(book,"book is issued")
        else:
            print("Book is not available")

    def return_book(self,book):
        if book not in self.books:
            self.books.append(book)
            print(book,"book is returned successfully")
        else:
            print("book is already exists")

lib = Library()
""" lib.available_books()
lib.wanted_book("sql")
lib.available_books()
lib.return_book('sql')
lib.available_books() """

while True:
    print("\n--- Library Menu ---")
    print("1. Display Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    if choice == '1':
        lib.available_books()
    elif choice == '2':
        book_name = str(input("Enter the name of the book you want to issue: ").strip()).lower()
        lib.wanted_book(book_name)
    elif choice == '3':
        book_name = input("Enter the name of the book you want to return: ").strip()
        lib.return_book(book_name)
    elif choice == '4':
        print("Thank you for using the lib system. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 4.")