# Recipe API Project

This project is a simple full-stack application built using Python and Flask.  
The goal of the project is to read recipe data from a JSON file, store it in a database, and expose REST APIs to fetch and search recipes.

A basic HTML frontend is also included to show how the APIs work.

## What this project does

- Reads recipe data from a JSON dataset
- Stores the data in a SQLite database
- Provides REST APIs to:
  - Get all recipes with pagination
  - Search recipes using filters
- Displays the results in a simple frontend UI

## Technologies used

- Python 3
- Flask (for backend APIs)
- SQLite (database)
- HTML and JavaScript (simple frontend)


## Project structure

recipe_API/
│
├── app.py              # Flask API logic
├── load_data.py        # Script to load JSON data into database
├── US_recipes_null.json
├── recipes.db          # SQLite database (created automatically)
├── index.html          # Simple frontend
└── README.md



## How the project works (simple flow)

1. The JSON file contains all recipe information.
2. `load_data.py` reads the JSON file and stores the data in a SQLite database.
3. `app.py` uses Flask to read data from the database and expose REST APIs.
4. The frontend calls these APIs and displays the results in a table.


## How to run the project

### Step 1: Install Flask
```bash
pip install flask
```
### Step 2: Load data into database (run once)


```bash
python load_data.py
```

This will create the `recipes.db` file and insert all recipe data.

### Step 3: Run the Flask server

```bash
python app.py
```

The server will start at:

```
http://127.0.0.1:5000
```

---

## API endpoints

### Get all recipes (paginated)

```
GET /api/recipes
```
### API 1 – Get All Recipes (Pagination + Sorting)
Example:

Default (page=1, limit=10)
http://127.0.0.1:5000/api/recipes

Page 1
http://127.0.0.1:5000/api/recipes?page=1

Page 2
http://127.0.0.1:5000/api/recipes?page=2

Custom limit
http://127.0.0.1:5000/api/recipes?limit=5

Page + limit
http://127.0.0.1:5000/api/recipes?page=3&limit=5
```
http://127.0.0.1:5000/api/recipes?page=1&limit=10
```

This returns recipes sorted by rating in descending order.

---

### API 2 - Search recipes

```
GET /api/recipes/search
```

Example:

```
http://127.0.0.1:5000/api/recipes/search?title=pie
```
Search by partial title
http://127.0.0.1:5000/api/recipes/search?title=chicken

Search by cuisine
http://127.0.0.1:5000/api/recipes/search?cuisine=American

Search by rating
http://127.0.0.1:5000/api/recipes/search?rating=4

Search by total cooking time
http://127.0.0.1:5000/api/recipes/search?total_time=60
This returns recipes that match the search criteria.

---

## Frontend

* The frontend is a simple HTML page
* It uses JavaScript `fetch()` to call the Flask APIs
* Recipes are shown in a table with Next and Previous buttons

Frontend URL:

```
http://127.0.0.1:5000/
```

---

## Notes

* NaN values in the dataset are converted to NULL before storing in the database
* Nutrients data is stored as JSON text since SQLite does not support JSON natively
* The database is used as the main data source instead of reading the JSON file repeatedly

---

## Final thoughts

This project helped me understand how to work with JSON data, databases, REST APIs, and basic frontend integration using Flask.






