# categories.py
from flask import Blueprint, request, jsonify
import cx_Oracle
from config import ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN

categories_bp = Blueprint('categories_bp', __name__)

def get_connection():
    return cx_Oracle.connect(ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN)

@categories_bp.route("/", methods=["GET"])
def list_categories():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT CATEGORY_ID, CATEGORY_NAME, DESCRIPTION FROM CATEGORIES")
        categories = []
        for row in cursor.fetchall():
            categories.append({
                "category_id": int(row[0]),
                "category_name": row[1],
                "description": row[2]
            })
        return jsonify(categories)
    except cx_Oracle.DatabaseError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
