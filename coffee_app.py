from flask import Flask, render_template_string, request, redirect, url_for
import pandas as pd
import numpy as np

app = Flask(__name__)

# Coffee menu stored in a pandas DataFrame
menu_df = pd.DataFrame({
    "name": ["Espresso", "Latte", "Cold Coffee", "Cappuccino", "Americano"],
    "price": [2.5, 3.5, 1.5, 4.0, 3.0]
})
# Order DataFrame (empty initially)
order_df = pd.DataFrame(columns=["name", "price"])

# HTML template (inline for simplicity)
TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Coffee Shop</title>
    <style>
        body { font-family: Arial; margin: 40px; background: #f9f9f9; }
        h1 { color: #444; }
        .menu, .order { margin: 20px 0; padding: 20px; border: 1px solid #ccc; border-radius: 8px; background: #fff; }
        button { margin-top: 10px; padding: 6px 12px; background: #444; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #666; }
    </style>
</head>
<body>
    <h1>☕ Coffee Ordering System</h1>

    <div class="menu">
        <h2>Menu</h2>
        <ul>
            {% for i, row in menu.iterrows() %}
                <li>{{ row["name"] }} - ${{ row["price"] }}
                    <form method="POST" action="/add/{{ i }}" style="display:inline;">
                        <button type="submit">Add</button>
                    </form>
                </li>
            {% endfor %}
        </ul>
    </div>

    <div class="order">
        <h2>Your Order</h2>
        {% if order.empty %}
            <p>No items yet.</p>
        {% else %}
            <ul>
                {% for i, row in order.iterrows() %}
                    <li>{{ row["name"] }} - ${{ row["price"] }}</li>
                {% endfor %}
            </ul>
            <p><strong>Total: ${{ total }}</strong></p>
        {% endif %}

        <form method="POST" action="/checkout">
            <button type="submit">Checkout</button>
        </form>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    global order_df
    total = np.round(order_df["price"].sum(), 2) if not order_df.empty else 0
    return render_template_string(TEMPLATE, menu=menu_df, order=order_df, total=total)

@app.route("/add/<int:item_id>", methods=["POST"])
def add_item(item_id):
    global order_df
    order_df = pd.concat([order_df, menu_df.iloc[[item_id]]], ignore_index=True)
    return redirect(url_for("index"))

@app.route("/checkout", methods=["POST"])
def checkout():
    global order_df
    if order_df.empty:
        return redirect(url_for("index"))
    order_df = pd.DataFrame(columns=["name", "price"])  # reset order
    return "<h2>✅ Order Confirmed! Thank you.</h2><a href='/'>Back to menu</a>"

if __name__ == "__main__":
    app.run(debug=True)
