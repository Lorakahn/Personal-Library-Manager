
import json
import os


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


