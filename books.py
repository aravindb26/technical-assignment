import requests
import sqlite3

url = "https://openlibrary.org/search.json"
response = requests.get(url, params={"q": "python", "limit": 5},
                        timeout=30)
response.raise_for_status()
books = response.json()["docs"]

conn = sqlite3.connect("books.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS books
(title TEXT, author TEXT, year INTEGER)""")

for book in books:
    cursor.execute("INSERT INTO books VALUES (?, ?, ?)", (
        book["title"],
        ", ".join(book.get("author_name", [])),
        book.get("first_publish_year")
    ))

conn.commit()
print(cursor.execute("SELECT * FROM books").fetchall())
conn.close()
