from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
import requests
from database import get_connection

products_bp = Blueprint("products_bp", __name__)
FAKESTORE_API = "https://fakestoreapi.com/products"

@products_bp.route("/", methods=["GET"])
def get_products():
    api_products = requests.get(FAKESTORE_API).json()

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT product_id, product_name, price, stock_quantity FROM PRODUCTS WHERE IS_ACTIVE='Y'")
    db_products = [{"product_id": r[0], "title": r[1], "price": float(r[2]), "stock": int(r[3]), "source": "db"}
                   for r in cur.fetchall()]
    cur.close()
    conn.close()

    return jsonify(api_products + db_products)
