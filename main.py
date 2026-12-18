
import os

from library_app.book_operations import (
    add_book,
    view_books,
    search_books,
    delete_book
)

from library_app.file_handler import (
    load_library,
    save_library
)

from library_app.api_lookup import lookup_book


DATA_FILE = os.path.join("data", "library.json")


def main_menu():
    print("\n===== PERSONAL LIBRARY MANAGER =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Search book using Open Library API")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")
    return choice


def main():
    books = load_library(DATA_FILE)

    while True:
        choice = main_menu()

        if choice == "1":
            old_length = len(books)
            books = add_book(books)

            if len(books) > old_length:
                save_library(DATA_FILE, books)

        elif choice == "2":
            view_books(books)

        elif choice == "3":
            search_books(books)

        elif choice == "4":
            old_length = len(books)
            delete_book(books)

            if len(books) < old_length:
                save_library(DATA_FILE, books)

        elif choice == "5":
            title = input("Enter book title: ").strip()

            if not title:
                print("Book title cannot be empty.")
                continue

            book = lookup_book(title)

            if book is not None:
                print("\nBook found:")

                for key, value in book.items():
                    print(f"{key}: {value}")

            else:
                print("No book information found.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
