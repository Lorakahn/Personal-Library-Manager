"""
Mini Project: Personal Library Manager
Covers: Errors & Exceptions (try/except), Modules & Packages, File I/O, JSON, CSV, the os module, and (as a bonus) the requests module.

🎯 Goal
You will build a console program that manages a personal book collection. Unlike your earlier projects, this one must be split across multiple files organized as a proper Python package, and all of your data must be saved to disk — so it's still there the next time you run the program.

By the end, your program should let the user:

Add a new book (title, author, year, genre)
View all books in the library
Search for a book by title or author
Delete a book
Export the library to a CSV file
Import books from a CSV file
(Bonus) Look up a book's details automatically from an online API


"""
DEFAULT_HEADERS = {"title": 50, "author": 50, "year": 8, "genre": 20}


def write_header(headers=DEFAULT_HEADERS):
    if not headers:
        return

    # Writing total character number
    total_character = 7 + sum(val + 1 for val in headers.values())
    print("-" * total_character)

    print("|", end="")
    print(f"{'ID':^5}", end="|")

    for key, val in headers.items():
        label = str(key)[:val]
        print(f"{label:^{val}}", end="|")

    print()
    print("-" * total_character)


def write_book(book_id, book, headers=DEFAULT_HEADERS):

    # Writing total character number
    total_character = 7 + sum(val + 1 for val in headers.values())
    
    print("|", end="")
    print(f"{str(book_id)[:5]:^5}", end="|")
    
    for key, val in headers.items():
        value = str(book.get(key, ""))[:val]
        print(f"{value:^{val}}", end="|")
    print()
    print("-" * total_character)

def view_books(view_books=[]):
    try:
        if len(view_books) > 0 :
            write_header()
            for bookid, book in enumerate(books, start=1):
                write_book(bookid, book)
        else:
            print("Book list is empty.")
    except Exception as e:
        print("An Error Occurred: ", e)
        return False


def add_book(books=[]):
    try:
        title = input("Enter the book's title: ")
        author = input("Enter the book's author: ")
        publish_year = input("Enter the book's publish year:")
        genre = input("Enter the book's genre:")

        book = dict()
        book["title"]= title
        book["author"]= author
        book["year"]= publish_year
        book["genre"]= genre
        books.append(book)
        # Hier called function for file writing
        # New books list write file....
        # file_hander.file_save(books)
        print("Book added successfully.")
        return books
    except Exception as e:
        print("An Error Occurred: ", e)
        return books

if __name__ == "__main__" :
    books =[
            {"title":"Son Ada", "author":"Zülfü Livaneli", "year":2000,"genre":"nowel"},
            {"title":"Son Ada 2", "author":"Zülfü Livaneli", "year":2002,"genre":"nowel"},
            {"title": "1984", "author": "George Orwell", "year": 1949, "genre":"nowel"},
            {"title": "Animal Farm", "author": "George Orwell", "year": 1945, "genre":"nowel"},
            {"title": "Brave New World", "author": "Aldous Huxley", "year": 1932, "genre":"nowel"},
            {"title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937, "genre":"nowel"},
            {"title": "Dune", "author": "Frank Herbert", "year": 1965, "genre":"nowel"},
        ]
    view_books(books)
    while ending_program:
        add_book(books)
        view_books(books)
        if input("Do you want to exit program (y/n): ").lower == "y" :
            break
    input("Good bye....")