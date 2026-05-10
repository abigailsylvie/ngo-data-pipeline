import sqlite3
import pandas as pd
print("Script started")

def load_data():
    # Step 1: read CSV
    df = pd.read_csv("data/beneficiaries.csv")
    
    # Step 2: connect to database
    conn = sqlite3.connect("data/ngo.db")
    cursor = conn.cursor()

    # Step 3: loop and insert
    for index, row in df.iterrows():
        cursor.execute("""
            INSERT INTO beneficiaries 
            (name, age, sex, region, location, aid_type, quantity, date, vulnerability_level)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            row["name"],
            row["age"],
            row["sex"],
            row["region"],
            row["location"],
            row["aid_type"],
            row["quantity"],
            row["date"],
            row["vulnerability_level"],
        ))

    # Step 4: save and close
    conn.commit()
    conn.close()
    print("Data loaded successfully!")
if __name__ == "__main__":
    load_data()