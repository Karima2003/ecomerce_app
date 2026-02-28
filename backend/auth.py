from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from database import get_connection
import cx_Oracle
import datetime

auth_bp = Blueprint("auth_bp", __name__)

# ------------------------------
# REGISTER
# ------------------------------
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    print("Data reçue :", data)  # DEBUG

    required_fields = ["first_name", "last_name", "email", "phone", "username", "password"]
    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({"error": f"{field} est requis"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Vérifier si username ou email existe déjà
        cursor.execute("""
            SELECT COUNT(*) FROM USERS 
            WHERE USERNAME=:un OR EMAIL=:em
        """, un=data["username"], em=data["email"])
        if cursor.fetchone()[0] > 0:
            return jsonify({"error": "Username ou email déjà utilisé"}), 400

        # Insérer dans CUSTOMERS
        customer_id = cursor.var(cx_Oracle.NUMBER)
        cursor.execute("""
            BEGIN
                INSERT INTO CUSTOMERS (CUSTOMER_ID, FIRST_NAME, LAST_NAME, EMAIL, PHONE)
                VALUES (SEQ_CUSTOMER.NEXTVAL, :fn, :ln, :em, :ph)
                RETURNING CUSTOMER_ID INTO :cid;
            END;
        """, fn=data["first_name"], ln=data["last_name"], em=data["email"], ph=data["phone"], cid=customer_id)

        # Insérer dans USERS
        user_id = cursor.var(cx_Oracle.NUMBER)
        cursor.execute("""
            BEGIN
                INSERT INTO USERS (USER_ID, CUSTOMER_ID, USERNAME, EMAIL, PASSWORD_HASH, ROLE)
                VALUES (SEQ_USER.NEXTVAL, :cid, :un, :em, :pw, 'customer')
                RETURNING USER_ID INTO :uid;
            END;
        """, cid=customer_id.getvalue(), un=data["username"], em=data["email"],
             pw=generate_password_hash(data["password"]), uid=user_id)

        conn.commit()
        return jsonify({
            "message": "Inscription réussie",
            "customer_id": int(customer_id.getvalue()),
            "user_id": int(user_id.getvalue())
        })

    except Exception as e:
        print("Erreur REGISTER :", e)  # DEBUG
        return jsonify({"error": "Erreur serveur lors de l'inscription"}), 500
    finally:
        cursor.close()
        conn.close()

# ------------------------------
# LOGIN
# ------------------------------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    if not data.get("username") or not data.get("password"):
        return jsonify({"error": "username et password requis"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT USER_ID, PASSWORD_HASH FROM USERS WHERE USERNAME=:un
        """, un=data["username"])
        user = cursor.fetchone()
        if not user or not check_password_hash(user[1], data["password"]):
            return jsonify({"error": "Identifiants invalides"}), 401

        token = create_access_token(identity=user[0], expires_delta=datetime.timedelta(hours=2))
        return jsonify({"token": token})
    except Exception as e:
        print("Erreur LOGIN :", e)
        return jsonify({"error": "Erreur serveur lors de la connexion"}), 500
    finally:
        cursor.close()
        conn.close()
