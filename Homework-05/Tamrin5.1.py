library = {
    "1": {
        "Title": "Koori",
        "Author": "Saramago",
        "Available": True
    }
}

while True:
    print("Library Management")

    choice = input("1. add book\n"
                   "2. show all books\n"
                   "3. search for a book\n"
                   "4. delete a book\n"
                   "5. borrow a book\n"
                   "6. return a book\n"
                   "7. exit\n"
                   "-> ")

    if choice == "1":
        book_id = input("Enter book id: ")

        if book_id in library.keys():
            print("The book exists.")
        else:
            book_name = input("Enter book name: ")
            book_author = input("Enter book author: ")

            library[book_id] = {
                "Title": book_name,
                "Author": book_author,
                "Available": True
            }

            print(f"The book {book_name} with id {book_id} added to library.")

    elif choice == "2":
        print("Library Books:")

        for book_id, book_info in library.items():
            print("-" * 40)
            print(f"Book id: {book_id}\n"
                  f"Book Title: {book_info['Title']}\n"
                  f"Book Author: {book_info['Author']}\n"
                  f"Available: {book_info['Available']}")
            print("-" * 40)

    elif choice == "3":
        user_book_name = input("Enter Book Name: ")
        found = False

        for book_id, book_info in library.items():
            if user_book_name.lower() in book_info["Title"].lower():
                print(f"The book {book_info['Title']} with id {book_id} exists.")
                found = True

        if found == False:
            print("Book not exists.")

    elif choice == "4":
        book_id = input("Enter book id: ")

        if book_id in library.keys():
            library.pop(book_id)
            print(f"The book with id {book_id} deleted.")
        else:
            print(f"The book with id {book_id} not exists.")

    elif choice == "5":
        book_id = input("Enter book id: ")

        if book_id in library.keys():
            if library[book_id]["Available"] == True:
                library[book_id]["Available"] = False
                print("Book borrowed successfully.")
            else:
                print("Book is not available.")
        else:
            print("Book not exists.")

    elif choice == "6":
        book_id = input("Enter book id: ")

        if book_id in library.keys():
            if library[book_id]["Available"] == False:
                library[book_id]["Available"] = True
                print("Book returned successfully.")
            else:
                print("Book was not borrowed.")
        else:
            print("Book not exists.")

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

    print()