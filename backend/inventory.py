# inventory.py
from flask import Blueprint, jsonify
import cx_Oracle
from config import ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN

inventory_bp = Blueprint('inventory_bp', __name__)

def get_connection():
    return cx_Oracle.connect(ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN)

@inventory_bp.route("/", methods=["GET"])
def inventory():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT PRODUCT_ID, TRANSACTION_TYPE, QUANTITY_CHANGE, TRANSACTION_DATE
            FROM INVENTORY_TRANSACTIONS
        """)
        transactions = []
        for row in cursor.fetchall():
            transactions.append({
                "product_id": int(row[0]),
                "type": row[1],
                "quantity_change": float(row[2]),
                "date": row[3].isoformat() if row[3] else None
            })
        return jsonify(transactions)
    except cx_Oracle.DatabaseError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
