import sqlite3
print("Script started")

def get_reports():
    conn = sqlite3.connect("data/ngo.db")
    cursor = conn.cursor()

    # Report 1: total beneficiaries
    cursor.execute("SELECT COUNT(*) FROM beneficiaries")
    total = cursor.fetchone()[0]
    print(f"Total beneficiaries: {total}")

    # Report 2: by region
    cursor.execute("SELECT region, COUNT(*) FROM beneficiaries GROUP BY region")
    regions = cursor.fetchall()
    print("\nBeneficiaries by region:")
    for row in regions:
        print(f"  {row[0]}: {row[1]}")

    # Report 3: by aid type
    cursor.execute("SELECT aid_type, COUNT(*) FROM beneficiaries GROUP BY aid_type")
    aid = cursor.fetchall()
    print("\nAid distribution:")
    for row in aid:
        print(f"  {row[0]}: {row[1]}")

    conn.close()

if __name__ == "__main__":
    get_reports()