from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.order_model import Base, Order

from flask import Flask, render_template, request, redirect, url_for, abort

DATABASE_URL = "sqlite:///order.db"

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("main_menu", table_number=1))

@app.route("/<table_number>")
def main_menu(table_number):
    return render_template("main_menu.html", table_number=table_number)

@app.route("/order/<table_number>", methods=["POST"])
def order(table_number):
    customer_name = request.form.get("customer_name")
    order_items = request.form.get("order_summary")
    if order_items:
        order_items = order_items.splitlines()
    else:
        order_items = []

    orders_string = ",".join(order_items)

    new_order = Order(
        customer_name=customer_name,
        orders=orders_string,
        table_number=table_number
    )

    try:
        session.add(new_order)
        session.commit()
        print(f"Order {new_order.id} saved successfully!")
    except Exception as e:
        session.rollback()
        print(f"error: {e}")

    data = {
        "customer_name": customer_name,
        "order_items": order_items,
        "table_number": table_number
    }

    return render_template("order_summary.html", data=data)

@app.route("/kitchen/")
def kitchen():
    orders = session.query(Order).order_by(Order.date_created).all()
    orders_json = []
    for order in orders:
        orders_json.append(order.toJSON())
    print(orders_json)
    return render_template("kitchen.html", orders=orders_json)

@app.route('/delete_order/<order_id>', methods=['POST'])
def delete_order(order_id):
    order_to_delete = session.query(Order).get(order_id)
    if order_to_delete is None:
        abort(404)
    try:
        session.delete(order_to_delete)
        session.commit()
        return redirect(url_for("kitchen"))
    except:
        print("error")
        return "error"

if __name__ == "__main__":
    app.run(debug=True)
