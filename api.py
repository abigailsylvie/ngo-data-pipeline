
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sqlite3

app = FastAPI(
    title="NGO Data Pipeline API",
    description="Data pipeline for NGO beneficiary tracking in Cameroon"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    conn = sqlite3.connect("data/ngo.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/beneficiaries")
def get_beneficiaries():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM beneficiaries")
    rows = cursor.fetchall()
    conn.close()
    return {"total": len(rows), "beneficiaries": [dict(r) for r in rows]}

@app.get("/regions")
def get_regions():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT region, COUNT(*) as count FROM beneficiaries GROUP BY region")
    rows = cursor.fetchall()
    conn.close()
    return {"regions": [{"region": r["region"], "count": r["count"]} for r in rows]}

@app.get("/aid-types")
def get_aid_types():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT aid_type, COUNT(*) as count FROM beneficiaries GROUP BY aid_type")
    rows = cursor.fetchall()
    conn.close()
    return {"aid_types": [{"type": r["aid_type"], "count": r["count"]} for r in rows]}