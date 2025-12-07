# Food Ordering System (Flask + SQLAlchemy)

A simple Food Ordering System built with Flask and SQLAlchemy (SQLite).  
Includes 3 models: Category, MenuItem, Order.

## Features
- CRUD for Categories and Menu Items
- Create and list Orders
- Simple REST API
- SQLite database (dev)
- Seed script to populate sample data

## How to run (local)
1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate   
venv\Scripts\activate     
```
2. Install requirements:
```bash
pip install -r requirements.txt
```
3. Initialize the database:
```bash
export FLASK_APP=app.py
flask db init   
flask db migrate -m "init"
flask db upgrade

python seed.py
```
4. Run the app:
```bash
python app.py
```

API endpoints:
- `GET /categories` — list categories
- `POST /categories` — create a category `{ "name": "Drinks" }`
- `GET /menu_items` — list menu items
- `POST /menu_items` — create menu item `{ "name": "Tea", "price": 1.5, "category_id": 1 }`
- `GET /orders` — list orders
- `POST /orders` — place order `{ "customer_name": "Ali", "menu_item_id": 1, "quantity": 2 }`

## Project structure
```
/food_ordering_system
├─ app.py
├─ models.py
├─ routes.py
├─ config.py
├─ seed.py
├─ requirements.txt
└─ README.md
```

