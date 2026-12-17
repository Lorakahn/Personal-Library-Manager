
import os

from library_app.file_handler import (
    load_library,
    save_library
)

from library_app.api_lookup import lookup_book


DATA_FILE = os.path.join("data", "library.json")
CSV_FILE = os.path.join("data", "library_export.csv")


def main_menu():
    print("\n===== PERSONAL LIBRARY MANAGER =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Export to CSV")
    print("6. Import from CSV")
    print("7. Search book using Open Library API")
    print("8. Exit")

    choice = input("Choose an option (1-8): ")

    return choice



# if __name__ == "__main__":
#     choice = main_menu()
#     print("Your choice is:", choice)




    
def main():
    books = load_library(DATA_FILE)

    while True:
        choice = main_menu()

        if choice == "1":
            print("Add book")

        elif choice == "2":
            print("View books")

        elif choice == "3":
            print("Search books")

        elif choice == "4":
            print("Delete book")

        elif choice == "5":
            print("Export CSV")

        elif choice == "6":
            print("Import CSV")

        elif choice == "7":
            title = input("Enter book title: ")
            book = lookup_book(title)

            if book is not None:
                print("\nBook found:")
                for key, value in book.items():
                    print(f"{key}: {value}")

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
