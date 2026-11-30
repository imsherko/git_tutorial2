
library = {"1": {"Title": "Koori", "Author": "Saramago", "Available": True}}

while True:
    print("Library Management")
    choice = input("1. add book\n"
                   "2. show all books\n"
                   "3. search for a book\n"
                   "4. delete a book\n"
                   "7. exit\n"
                   "-> ")
    if choice == '1':
        book_id = input("enter book id: ")
        if book_id in library.keys():
            print("the book exists.")
        else:
            book_name = input("enter book name: ")
            book_author = input("enter book author: ")
            library[book_id] = {"Title": book_name, "Author": book_author}
            print(f"the book {book_name} with id {book_id} added to library.")

    elif choice == '2':
        print("Library Books:")
        for book_id, book_info in library.items():
            print("-"*40)
            print(f"Book id: {book_id}\n"
                  f"Book Title: {book_info["Title"]}\n"
                  f"Book Author: {book_info["Author"]}")
            print("-" * 40)

    elif choice == "3":
        user_book_name = input("Enter Book Name: ")
        for book_id, book_info in library.items():
            if user_book_name.lower() in book_info['Title'].lower():
                print(f"The {user_book_name} book with {book_id} exits.")
            else:
                print(f"The {user_book_name} not exits.")

    elif choice == "4":
        book_id = input("enter book id: ")
        if book_id in library.keys():
            library.pop(book_id)
            print(f"The book with id {book_id} deleted. ")
        else:
            print(f"The book with {book_id} not exits.")

    elif choice == "7":
        break
    print()
print("Library Management")









