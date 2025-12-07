from flask import Flask, jsonify, request, abort
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_FILE = "database.db"

# Initialize database
def init_db():
    if not os.path.exists(DB_FILE):
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        
        # Categories table
        c.execute("""
            CREATE TABLE categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        """)
        
        # Menu items table
        c.execute("""
            CREATE TABLE menu_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                category_id INTEGER,
                FOREIGN KEY (category_id) REFERENCES categories(id)
            )
        """)
        
        # Orders table
        c.execute("""
            CREATE TABLE orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT DEFAULT 'Customer',
                menu_item_id INTEGER,
                quantity INTEGER,
                FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
            )
        """)
        
        # Seed data
        c.execute("INSERT INTO categories (name) VALUES (?)", ("Drinks",))
        c.execute("INSERT INTO categories (name) VALUES (?)", ("Food",))
        
        c.execute("INSERT INTO menu_items (name, price, category_id) VALUES (?, ?, ?)", ("Burger", 5.0, 2))
        c.execute("INSERT INTO menu_items (name, price, category_id) VALUES (?, ?, ?)", ("Pizza", 7.5, 2))
        c.execute("INSERT INTO menu_items (name, price, category_id) VALUES (?, ?, ?)", ("Coke", 1.5, 1))
        c.execute("INSERT INTO menu_items (name, price, category_id) VALUES (?, ?, ?)", ("Water", 1.0, 1))
        
        conn.commit()
        conn.close()

# Helper to query database
def query_db(query, args=(), one=False):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(query, args)
    rv = cur.fetchall()
    conn.commit()
    conn.close()
    return (rv[0] if rv else None) if one else rv

init_db()

# Routes
@app.route("/api/categories", methods=["GET"])
def get_categories():
    rows = query_db("SELECT * FROM categories")
    return jsonify([dict(r) for r in rows])

@app.route("/api/menu_items", methods=["GET"])
def get_menu_items():
    rows = query_db("""
        SELECT m.id, m.name, m.price, m.category_id, c.name as category_name
        FROM menu_items m
        LEFT JOIN categories c ON m.category_id = c.id
    """)
    return jsonify([dict(r) for r in rows])

@app.route("/api/orders", methods=["GET"])
def get_orders():
    rows = query_db("""
        SELECT o.id, o.customer_name, o.quantity, o.menu_item_id, m.name as menu_item_name
        FROM orders o
        LEFT JOIN menu_items m ON o.menu_item_id = m.id
    """)
    return jsonify([dict(r) for r in rows])

@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    menu_item_id = data.get("menu_item_id")
    quantity = data.get("quantity", 1)
    if not menu_item_id or quantity < 1:
        return abort(400, "Invalid data")
    query_db("INSERT INTO orders (menu_item_id, quantity) VALUES (?, ?)", (menu_item_id, quantity))
    return jsonify({"message": "Order created"}), 201

@app.route("/api/orders/<int:order_id>", methods=["PUT"])
def update_order(order_id):
    data = request.get_json()
    quantity = data.get("quantity")
    if not quantity or quantity < 1:
        return abort(400, "Invalid quantity")
    query_db("UPDATE orders SET quantity = ? WHERE id = ?", (quantity, order_id))
    return jsonify({"message": "Order updated"})

@app.route("/api/orders/<int:order_id>", methods=["DELETE"])
def delete_order(order_id):
    query_db("DELETE FROM orders WHERE id = ?", (order_id,))
    return jsonify({"message": "Order deleted"})

if __name__ == "__main__":
    app.run(debug=True)
