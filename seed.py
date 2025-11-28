from app import create_app
from models import db, Product

app = create_app()

with app.app_context():
    db.drop_all()  # Optional: resets DB to clean state
    db.create_all()

    # Add products
    db.session.add(Product(product_id="P001", name="Pen", stock=100, price=10, tax_percentage=5))
    db.session.add(Product(product_id="P002", name="Notebook", stock=50, price=50, tax_percentage=10))
    db.session.add(Product(product_id="P003", name="Pencil", stock=200, price=5, tax_percentage=3))

    db.session.commit()
    print("Database seeded successfully!")
