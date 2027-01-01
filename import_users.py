import csv
import sqlite3

# Connect to the database and create the table
conn = sqlite3.connect("users.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
""")

inserted = 0
skipped = 0

try:
    # Read the CSV file, one row at a time
    with open("users.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()

            # Skip rows with missing or bad data
            if not name or not email or "@" not in email:
                skipped += 1
                continue

            # Duplicate emails are ignored
            cur = conn.execute(
                "INSERT OR IGNORE INTO users(name, email) VALUES (?, ?)",
                (name, email),
            )
            if cur.rowcount == 1:
                inserted += 1
            else:
                skipped += 1

    conn.commit()  # save the data
    print(f"Inserted: {inserted}, Skipped: {skipped}")
except FileNotFoundError:
    print("Error: users.csv was not found.")
finally:
    conn.close()