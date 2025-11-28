from flask import Flask, render_template, request, redirect, url_for
from decimal import Decimal
from config import Config
from models import db, Product, Customer, Invoice
from utils import calculate_balance_denominations

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        return redirect(url_for("billing"))

    @app.route("/billing", methods=["GET", "POST"])
    def billing():
        if request.method == "POST":
            email = request.form.get("email")
            paid = Decimal(request.form.get("paid_amount") or 0)

            products = request.form.getlist("product_id[]")
            quantities = request.form.getlist("quantity[]")
            subtotal = Decimal("0.00")
            total_tax = Decimal("0.00")
            product_details = []

            for pid, qty in zip(products, quantities):
                if not pid or not qty:
                    continue
                product = Product.query.filter_by(product_id=pid.strip()).first()
                if product:
                    qty = Decimal(qty)
                    line_price = product.price * qty
                    line_tax = (line_price * product.tax_percentage) / Decimal(100)

                    subtotal += line_price
                    total_tax += line_tax
                    product_details.append({
                        "id": pid,
                        "unit_price": product.price,
                        "qty": qty,
                        "line_price": line_price,
                        "tax": line_tax
                    })

            net_price = subtotal + total_tax
            rounded_price = Decimal(int(net_price))
            balance = paid - rounded_price

            if balance > 0:
                balance_denoms = calculate_balance_denominations(balance)
            else:
                balance_denoms = {}

            customer = Customer(email=email)
            db.session.add(customer)
            invoice = Invoice(customer=customer, total_price=subtotal, total_tax=total_tax,
                              net_price=net_price, rounded_net_price=rounded_price, balance=balance)
            db.session.add(invoice)
            db.session.commit()

            balance_denoms = calculate_balance_denominations(balance)
            print(balance_denoms)
            print(product_details)
            return render_template("invoice_page.html", invoice=invoice, items=product_details,
                                   balance_denoms=balance_denoms)

        return render_template("billing_form.html")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
