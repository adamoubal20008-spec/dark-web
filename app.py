from flask import Flask, render_template

app = Flask(__name__)

products = [
    {"id": 1, "name": " this card contain 347USD", "price": 25, "image": "1012usd.jpg.jpg"},
    {"id": 2, "name": " this card contain 390USD", "price": 38, "image": "340usd.jpg.jpg"},
    {"id": 3, "name": " this card contain 439USD", "price": 50, "image": "460usd.jpg.jpg"},
    {"id": 4, "name": " this card contain 550USD", "price": 75, "image": "900usd.jpg.jpg"}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/product/<int:product_id>")
def product_page(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        return "Product not found", 404
    return render_template("product.html", product=product)

@app.route("/payment/<int:product_id>")
def payment_page(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        return "Product not found", 404
    return render_template("payment.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)