"""Problem Statement 1, Q3: CSV Data Import to a Database.

Reads user information (name, email) from a CSV file and inserts it into
a SQLite database. A sample users.csv is created automatically if it does
not already exist, so the script runs as-is.
"""
import csv
import os
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"

SAMPLE_ROWS = [
    ("Amit Verma", "amit.verma@example.com"),
    ("Hariom Kumar", "hariom@example.com"),
    ("Priya Sharma", "priya.sharma@example.com"),
    ("Rahul Verma", "rahul.verma@example.com"),
    ("Sneha Patel", "sneha.patel@example.com"),
]


def ensure_sample_csv(path=CSV_FILE):
    """Create a sample CSV with a header row if the file is missing."""
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "email"])
            writer.writerows(SAMPLE_ROWS)
        print(f"Created sample file {path}")


def import_csv_to_db(csv_path=CSV_FILE, db_path=DB_FILE):
    """Read the CSV and insert every row into the users table."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    inserted = skipped = 0
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()
            if not name or not email:
                skipped += 1
                continue
            try:
                cursor.execute(
                    "INSERT INTO users (name, email) VALUES (?, ?)",
                    (name, email),
                )
                inserted += 1
            except sqlite3.IntegrityError:
                skipped += 1  # duplicate email
    conn.commit()
    print(f"Inserted {inserted} rows, skipped {skipped} rows.")
    return conn


def display_users(conn):
    """Print all users currently stored in the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email FROM users ORDER BY id")
    rows = cursor.fetchall()
    print(f"\n{'ID':<4}{'Name':<22}{'Email'}")
    print("-" * 60)
    for user_id, name, email in rows:
        print(f"{user_id:<4}{name:<22}{email}")
    print(f"\nTotal users in database: {len(rows)}")


if __name__ == "__main__":
    ensure_sample_csv()
    connection = import_csv_to_db()
    display_users(connection)
    connection.close()
