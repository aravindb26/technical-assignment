import csv
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS users
(name TEXT, email TEXT)""")

with open("users.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        cursor.execute("INSERT INTO users VALUES (?, ?)",
                       (row["name"], row["email"]))

conn.commit()
conn.close()
