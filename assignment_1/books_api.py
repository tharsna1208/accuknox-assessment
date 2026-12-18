import requests
import sqlite3
url = "https://openlibrary.org/search.json"
params = {
    "q": "the lord of the rings",
    "fields": "title,author_name,first_publish_year",
    "limit": 5
}
try:
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    books = data.get("docs", [])

except requests.exceptions.RequestException as e:
    print("API request failed:", e)
    raise SystemExit(1)

processed_books = []
for book in books:
    title = book.get("title")
    authors = book.get("author_name") or []
    author = ", ".join(authors)
    year = book.get("first_publish_year")
    processed_books.append((title, author, year))

print("Books fetched successfully!\n")
for title, author, year in processed_books:
    print("Title:", title)
    print("Author:", author)
    print("Publication Year:", year)
    print("-" * 40)

conn = sqlite3.connect("books.db")

try:
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)
    cursor.execute("DELETE FROM books")
    cursor.executemany("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, processed_books)

    conn.commit()

    print("\nBooks inserted successfully")

    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()

    print("\nBooks retrieved from database:")

    for row in rows:
        print(row)

except sqlite3.Error as e:
    conn.rollback()
    print("Database error:", e)

finally:
    conn.close()
