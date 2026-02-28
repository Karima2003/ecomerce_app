from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
import requests
from database import get_connection

products_bp = Blueprint("products", __name__)
FAKESTORE_API = "https://fakestoreapi.com/products"

@products_bp.route("/products", methods=["GET"])
def get_products():
    # Produits API
    api_products = requests.get(FAKESTORE_API).json()

    # Produits Oracle
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT product_id, product_name, price, stock_quantity
        FROM products WHERE is_active='Y'
    """)

    db_products = [{
        "product_id": r[0],
        "title": r[1],
        "price": r[2],
        "stock": r[3],
        "source": "db"
    } for r in cur.fetchall()]

    return jsonify(api_products + db_products)


@products_bp.route("/products/search", methods=["GET"])
def search_products():
    q = request.args.get("q", "").lower()
    products = requests.get(FAKESTORE_API).json()
    return jsonify([p for p in products if q in p["title"].lower()])


@products_bp.route("/products", methods=["POST"])
@jwt_required()
def add_product():
    data = request.json
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO products (product_name, price, stock_quantity, is_active)
        VALUES (:n, :p, :s, 'Y')
    """, n=data["title"], p=data["price"], s=data["stock"])

    conn.commit()
    return jsonify({"message": "Produit ajouté en base Oracle"}), 201
