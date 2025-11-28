from flask_sqlalchemy import SQLAlchemy
from decimal import Decimal
from datetime import datetime

db = SQLAlchemy()

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    tax_percentage = db.Column(db.Numeric(5, 2), nullable=False)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), nullable=False)

class Invoice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey("customer.id"))
    total_price = db.Column(db.Numeric(10, 2))
    total_tax = db.Column(db.Numeric(10, 2))
    net_price = db.Column(db.Numeric(10, 2))
    rounded_net_price = db.Column(db.Numeric(10, 2))
    balance = db.Column(db.Numeric(10, 2))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    customer = db.relationship("Customer", backref="invoices")
