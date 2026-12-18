
import json
import os
import csv


def load_library(filepath):
    """
    Load books from a JSON file.
    Return an empty list if the file does not exist.
    """

    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            books = json.load(file)

        if not isinstance(books, list):
            raise ValueError("Library data must be a list.")

        return books

    except json.JSONDecodeError:
        print("Error: The JSON file is corrupted.")
        return []


def save_library(filepath, books):
    """
    Save the book list into a JSON file.
    """

    folder = os.path.dirname(filepath)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)

    print("Library saved successfully.")



def export_to_csv(filepath, books):
    """
    Export the book list into a CSV file.
    """

    if not books:
        print("Error: No books to export.")
        return

    folder = os.path.dirname(filepath)

    if folder:
        os.makedirs(folder, exist_ok=True)

    fieldnames = ["title", "author", "year", "genre"]

    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(books)

    print("Library exported to CSV successfully.")

def import_from_csv(filepath):
    """
    Load books from a CSV file.
    Return an empty list if the file does not exist.
    """

    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            books = []

            for row in reader:
                year_raw = row.get("year", "")
                try:
                    year = int(year_raw) if year_raw != "" else None
                except ValueError:
                    year = year_raw

                books.append({
                    "title": row.get("title", ""),
                    "author": row.get("author", ""),
                    "year": year,
                    "genre": row.get("genre", ""),
                })

            return books

    except (csv.Error, OSError):
        print("Error: The CSV file could not be read.")
        return []
