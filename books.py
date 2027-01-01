import sqlite3
import requests

URL = "https://openlibrary.org/search.json?q=python&limit=20"


def fetch_books():
    response = requests.get(URL, timeout=30)
    response.raise_for_status()  # stop if the server sends an error
    return response.json()["docs"]


def save_books(conn, books):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            UNIQUE (title, author)
        )
    """)
    for book in books:
        title = book.get("title", "Unknown")
        author = ", ".join(book.get("author_name", ["Unknown"]))
        year = book.get("first_publish_year")
        conn.execute(
            "INSERT OR IGNORE INTO books(title, author, year) VALUES (?, ?, ?)",
            (title, author, year),
        )
    conn.commit()


def show_books(conn):
    for title, author, year in conn.execute("SELECT title, author, year FROM books"):
        print(f"{title} | {author} | {year or 'Unknown'}")


def main():
    conn = sqlite3.connect("books.db")
    try:
        save_books(conn, fetch_books())
        show_books(conn)
    except requests.RequestException as error:
        print(f"Could not fetch books: {error}")
    finally:
        conn.close()


main()