import json
import sqlite3

DB_NAME = "recipes.db"
JSON_FILE = "US_recipes_null.json"


def clean(value):
    if value is None:
        return None
    if isinstance(value, str) and value.lower() == "nan":
        return None
    return value
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    cuisine TEXT,
    rating REAL,
    prep_time INTEGER,
    cook_time INTEGER,
    total_time INTEGER,
    description TEXT,
    nutrients TEXT,
    serves TEXT
)
""")


with open(JSON_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)


for item in data.values():
    cursor.execute("""
        INSERT INTO recipes (
            title, cuisine, rating,
            prep_time, cook_time, total_time,
            description, nutrients, serves
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        item.get("title"),
        item.get("cuisine"),
        clean(item.get("rating")),
        clean(item.get("prep_time")),
        clean(item.get("cook_time")),
        clean(item.get("total_time")),
        item.get("description"),
        json.dumps(item.get("nutrients")),
        item.get("serves")
    ))

conn.commit()
conn.close()

print("Data loaded")
