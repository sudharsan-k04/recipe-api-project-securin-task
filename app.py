from flask import Flask, request, jsonify, send_from_directory

import sqlite3
import json

app = Flask(__name__)
DB_NAME = "recipes.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/api/recipes", methods=["GET"])
def get_all_recipes():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))
    offset = (page - 1) * limit

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM recipes")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT * FROM recipes
        ORDER BY rating DESC
        LIMIT ? OFFSET ?
    """, (limit, offset))

    rows = cursor.fetchall()
    conn.close()

    data = []
    for row in rows:
        recipe = dict(row)
        recipe["nutrients"] = (
            json.loads(recipe["nutrients"])
            if recipe["nutrients"] else None
        )
        data.append(recipe)

    return jsonify({
        "page": page,
        "limit": limit,
        "total": total,
        "data": data
    })

@app.route("/api/recipes/search", methods=["GET"])
def search_recipes():
    title = request.args.get("title")
    cuisine = request.args.get("cuisine")
    rating = request.args.get("rating")
    total_time = request.args.get("total_time")

    query = "SELECT * FROM recipes WHERE 1=1"
    params = []

    if title:
        query += " AND title LIKE ?"
        params.append(f"%{title}%")

    if cuisine:
        query += " AND cuisine = ?"
        params.append(cuisine)

    if rating:
        query += " AND rating >= ?"
        params.append(float(rating))

    if total_time:
        query += " AND total_time <= ?"
        params.append(int(total_time))
  
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    results = []
    for row in rows:
        recipe = dict(row)
        recipe["nutrients"] = (
            json.loads(recipe["nutrients"])
            if recipe["nutrients"] else None
        )
        results.append(recipe)

    return jsonify({"data": results})
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


if __name__ == "__main__":
    app.run(debug=True)
