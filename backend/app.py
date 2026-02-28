from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from auth import auth_bp
from products import products_bp
from cart import cart_bp
from reviews import reviews_bp
from orders import orders_bp
from config import JWT_SECRET_KEY

app = Flask(__name__)
CORS(app)

app.config["JWT_SECRET_KEY"] = JWT_SECRET_KEY
jwt = JWTManager(app)

app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(products_bp, url_prefix="/products")
app.register_blueprint(cart_bp, url_prefix="/cart")
app.register_blueprint(reviews_bp, url_prefix="/reviews")
app.register_blueprint(orders_bp, url_prefix="/orders")

@app.route("/")
def index():
    return jsonify({"message": "Backend E-commerce fonctionne !"})

if __name__ == "__main__":
    app.run(debug=True)
