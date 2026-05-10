from faker import Faker
import pandas as pd
import random

fake = Faker("fr_FR")
regions = [
    "Adamaoua",
    "Centre",
    "Est",
    "Extrême-Nord",
    "Littoral",
    "Nord",
    "Nord-Ouest",
    "Ouest",
    "Sud",
    "Sud-Ouest"
]
aid_types = ["Food basket", "Medical kit", "School supplies", "Cash transfer"]
vulnerability_levels = ["Low", "Medium", "High"]
cities = [
    "Yaoundé", "Douala", "Bafoussam", "Garoua",
    "Maroua", "Bamenda", "Bertoua", "Ngaoundéré",
    "Ebolowa", "Kumba"
]

rows = []
for i in range(100):
    sex = random.choice(["Male", "Female"])
    if sex == "Male":
        name = fake.name_male()
    else:
        name = fake.name_female()
    row = {
        "name": name,
        "age": random.randint(18, 70),
        "sex": sex,
        "region": random.choice(regions),
        "location": random.choice(cities),
        "aid_type": random.choice(aid_types),
        "quantity": random.randint(1, 10),
        "date": fake.date_between(start_date="-1y", end_date="today"),
        "vulnerability_level": random.choice(vulnerability_levels),
    }
    rows.append(row)

df = pd.DataFrame(rows)
df.to_csv("data/beneficiaries.csv", index=False)
print(f"Generated {len(df)} rows")