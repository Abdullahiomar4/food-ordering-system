from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    menu_items = db.relationship('MenuItem', back_populates='category', cascade='all, delete-orphan')

    def to_dict(self):
        return {"id": self.id, "name": self.name}

class MenuItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    price = db.Column(db.Float, nullable=False, default=0.0)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    category = db.relationship('Category', back_populates='menu_items')
    orders = db.relationship('Order', back_populates='menu_item', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "category_id": self.category_id,
            "category_name": self.category.name if self.category else None
        }

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(120), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey('menu_item.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    placed_at = db.Column(db.DateTime, default=datetime.utcnow)
    menu_item = db.relationship('MenuItem', back_populates='orders')

    def to_dict(self):
        return {
            "id": self.id,
            "customer_name": self.customer_name,
            "menu_item_id": self.menu_item_id,
            "menu_item_name": self.menu_item.name if self.menu_item else None,
            "quantity": self.quantity,
            "placed_at": self.placed_at.isoformat()
        }
