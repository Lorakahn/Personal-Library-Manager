import requests

def lookup_book(title):
    try:
        response = requests.get(
            "https://openlibrary.org/search.json",
            params={
                "title": title,
                "fields": "title,author_name,first_publish_year,subject",
                "limit": 1
            },
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        results = data.get("docs", [])

        if not results:
            print("Book not found.")
            return None
        
        result = results[0]
        authors = result.get("author_name") or []
        year = result.get("first_publish_year")
        subjects = result.get("subject") or []

        if not result.get("title") or not authors or year is None:
            print("Book information is incomplete.")
            return None
        
        book = {
            "title": result["title"],
            "author": ", ".join(authors),
            "year": year,
            "genre": subjects[0] if subjects else "Unknown"
        }
        return book
    
    except requests.exceptions.Timeout:
        print("The request timed out.")
        return None

    except requests.exceptions.ConnectionError:
        print("Could not connect to Open Library.")
        return None

    except requests.exceptions.RequestException:
        print("An error occurred while looking up the book.")
        return None