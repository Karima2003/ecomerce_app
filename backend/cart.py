from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import get_connection

cart_bp = Blueprint("cart_bp", __name__)

@cart_bp.route("/", methods=["POST"])
@jwt_required()
def add_cart():
    user_id = get_jwt_identity()
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO CART (CART_ID, USER_ID, PRODUCT_ID, QUANTITY) VALUES (SEQ_CART.NEXTVAL, :u, :p, :q)",
                u=user_id, p=data["product_id"], q=data["quantity"])
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Produit ajouté au panier"})

@cart_bp.route("/", methods=["GET"])
@jwt_required()
def get_cart():
    user_id = get_jwt_identity()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT P.PRODUCT_NAME, C.QUANTITY
        FROM CART C JOIN PRODUCTS P ON C.PRODUCT_ID = P.PRODUCT_ID
        WHERE C.USER_ID = :u
    """, u=user_id)
    items = [{"product_name": r[0], "quantity": r[1]} for r in cur.fetchall()]
    cur.close()
    conn.close()
    return jsonify(items)
