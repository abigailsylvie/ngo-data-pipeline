import sqlite3

def create_database():
    # Step 1: connect to SQLite (creates ngo.db file)
    conn = sqlite3.connect("data/ngo.db")
    cursor = conn.cursor()

    # Step 2: create the table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS beneficiaries (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    name                TEXT,
    age                 INTEGER,
    sex                 TEXT,
    region              TEXT,
    location            TEXT,
    aid_type            TEXT,
    quantity            INTEGER,
    date                DATE,
    vulnerability_level TEXT
        )
    """)

    # Step 3: save and close
    conn.commit()
    conn.close()
    print("Database created successfully!")

if __name__ == "__main__":
    create_database()