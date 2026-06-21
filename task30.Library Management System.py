books = ["Python", "Java", "C++"]

while True:
    print("\n1.View Books")
    print("2.Borrow Book")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        print(books)

    elif choice == "2":
        book = input("Book Name: ")

        if book in books:
            books.remove(book)
            print("Book Borrowed")

    elif choice == "3":
        break