"""Problem Statement 1, Q1: API Data Retrieval and Storage.

Fetches a list of books (title, author, publication year) from a public
REST API in JSON format, stores them in a local SQLite database, and
displays the retrieved data. If the API is unreachable, built-in sample
data is used so the script still runs end to end.
"""
import sqlite3

import requests

API_URL = "https://openlibrary.org/search.json?q=python+programming&limit=10"

SAMPLE_BOOKS = [
    {"title": "Learning Python", "author": "Mark Lutz", "year": 2013},
    {"title": "Fluent Python", "author": "Luciano Ramalho", "year": 2022},
    {"title": "Python Crash Course", "author": "Eric Matthes", "year": 2023},
    {"title": "Automate the Boring Stuff with Python",
     "author": "Al Sweigart", "year": 2019},
    {"title": "Effective Python", "author": "Brett Slatkin", "year": 2019},
]


def fetch_books():
    """Fetch books from the REST API; fall back to sample data offline."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        books = []
        for doc in response.json().get("docs", []):
            title = doc.get("title")
            authors = doc.get("author_name") or ["Unknown"]
            year = doc.get("first_publish_year")
            if title and year:
                books.append({"title": title, "author": authors[0],
                              "year": year})
        if books:
            print(f"Fetched {len(books)} books from the API.")
            return books
    except requests.RequestException as exc:
        print(f"API not reachable ({exc}); using sample data.")
    return SAMPLE_BOOKS


def store_books(books, db_path="books.db"):
    """Create the books table (if needed) and insert the records."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER
        )
    """)
    cursor.execute("DELETE FROM books")  # clear old rows first
    cursor.executemany(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        [(b["title"], b["author"], b["year"]) for b in books],
    )
    conn.commit()
    return conn


def display_books(conn):
    """Read the stored rows back from SQLite and print them."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, title, author, publication_year FROM books ORDER BY id")
    rows = cursor.fetchall()
    print(f"\n{'ID':<4}{'Title':<45}{'Author':<22}{'Year'}")
    print("-" * 80)
    for book_id, title, author, year in rows:
        print(f"{book_id:<4}{title[:43]:<45}{author[:20]:<22}{year}")
    print(f"\nTotal books stored: {len(rows)}")


if __name__ == "__main__":
    books = fetch_books()
    connection = store_books(books)
    display_books(connection)
    connection.close()
