from flask import Blueprint, request, jsonify
from models import db, Category, MenuItem, Order

bp = Blueprint('api', __name__)

# Categories
@bp.route('/categories', methods=['GET'])
def get_categories():
    categories = Category.query.all()
    return jsonify([{"id": c.id, "name": c.name} for c in categories])

@bp.route('/categories', methods=['POST'])
def create_category():
    data = request.json
    c = Category(name=data['name'])
    db.session.add(c)
    db.session.commit()
    return jsonify({"id": c.id, "name": c.name}), 201

# Menu items
@bp.route('/menu_items', methods=['GET'])
def get_menu_items():
    items = MenuItem.query.all()
    return jsonify([{"id": i.id, "name": i.name, "price": i.price, "category_id": i.category_id} for i in items])

@bp.route('/menu_items', methods=['POST'])
def create_menu_item():
    data = request.json
    item = MenuItem(name=data['name'], price=data['price'], category_id=data['category_id'])
    db.session.add(item)
    db.session.commit()
    return jsonify({"id": item.id, "name": item.name}), 201

# Orders
@bp.route('/orders', methods=['GET'])
def get_orders():
    orders = Order.query.all()
    return jsonify([{
        "id": o.id,
        "customer_name": o.customer_name,
        "menu_item_id": o.menu_item_id,
        "menu_item_name": o.menu_item.name if o.menu_item else None,
        "quantity": o.quantity,
        "placed_at": o.placed_at.isoformat()
    } for o in orders])

@bp.route('/orders', methods=['POST'])
def create_order():
    data = request.json
    order = Order(customer_name=data['customer_name'], menu_item_id=data['menu_item_id'], quantity=data['quantity'])
    db.session.add(order)
    db.session.commit()
    return jsonify({"id": order.id, "customer_name": order.customer_name}), 201
