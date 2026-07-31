from app import app, db, Product

with app.app_context():
    Product.query.delete()

    p1 = Product(name="Wireless Headphones", price=1499)
    p2 = Product(name="Smart Watch", price=2999)
    p3 = Product(name="Laptop Bag", price=799)
    p4 = Product(name="Bluetooth Speaker", price=1999)

    db.session.add_all([p1, p2, p3, p4])
    db.session.commit()

    print("Products added successfully!")