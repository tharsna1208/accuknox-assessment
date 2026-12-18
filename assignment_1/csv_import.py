import csv
import sqlite3
from pathlib import Path
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")
csv_file = Path(__file__).parent / "data" / "users.csv"
with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    users = [
        (row["name"], row["email"])
        for row in reader
    ]

    cursor.executemany(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        users
    )
conn.commit()
print("Users inserted successfully!")
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
print("\nUsers retrieved from database:")
for row in rows:
    print(row)

conn.close()
