library = {}

while True:
    print("\n1.Add Book  2.Remove Book  3.Search  4.Update  5.Report  6.Stats  7.Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        bid = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        year = input("Year: ")

        library[bid] = {"title": title, "author": author, "year": year}
        print("Book Added!")

    elif ch == "2":
        bid = input("Book ID to remove: ")
        if bid in library:
            del library[bid]
            print("Book Removed!")
        else:
            print("Not Found")

    elif ch == "3":
        bid = input("Book ID to search: ")
        if bid in library:
            print("Found:", library[bid])
        else:
            print("Not Found")

    elif ch == "4":
        bid = input("Book ID to update: ")
        if bid in library:
            new_title = input("New Title: ")
            library[bid]["title"] = new_title
            print("Updated!")
        else:
            print("Not Found")

    elif ch == "5":
        print("\n--- Library Report ---")
        for bid, info in library.items():
            print(bid, ":", info)

    elif ch == "6":
        print("\n--- Statistics ---")
        print("Total Books:", len(library))

    elif ch == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")