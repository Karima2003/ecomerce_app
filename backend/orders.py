from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import get_connection
import cx_Oracle

orders_bp = Blueprint("orders_bp", __name__)

@orders_bp.route("/create", methods=["POST"])
@jwt_required()
def create_order():
    user_id = get_jwt_identity()
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    out_order_id = cur.var(cx_Oracle.NUMBER)

    try:
        cur.callproc("SP_CREATE_ORDER", [user_id,
                                         data.get("shipping_address_id"),
                                         data.get("billing_address_id"),
                                         data.get("payment_method"),
                                         out_order_id])
        conn.commit()
        return jsonify({"message": "Commande créée", "order_id": out_order_id.getvalue()})
    finally:
        cur.close()
        conn.close()
