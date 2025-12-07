from app import app
from models import db, Category, MenuItem, Order

with app.app_context():
    db.drop_all()
    db.create_all()

    # Create categories
    drinks = Category(name='Drinks')
    snacks = Category(name='Snacks')
    meals = Category(name='Meals')
    db.session.add_all([drinks, snacks, meals])
    db.session.commit()

    # Create menu items
    items = [
        MenuItem(name='Tea', price=1.0, category=drinks),
        MenuItem(name='Coffee', price=1.5, category=drinks),
        MenuItem(name='Fries', price=2.5, category=snacks),
        MenuItem(name='Burger', price=5.0, category=meals),
    ]
    db.session.add_all(items)
    db.session.commit()

    # Create a sample order
    sample_order = Order(customer_name='Test User', menu_item=items[3], quantity=1)
    db.session.add(sample_order)
    db.session.commit()

    print('Database seeded with sample data.')
