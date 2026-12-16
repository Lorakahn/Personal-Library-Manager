from library_app.api_lookup import lookup_book

while True:
    title = input("Enter book title (or exit): ")

    if title.lower() == "exit":
        break

    book = lookup_book(title)

    if book is not None:
        for key, value in book.items():
            print(f"{key}: {value}")

    print()