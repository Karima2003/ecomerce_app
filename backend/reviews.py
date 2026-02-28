from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import get_connection

reviews_bp = Blueprint("reviews_bp", __name__)

# Ajouter un avis
@reviews_bp.route("/add", methods=["POST"])
@jwt_required()
def add_review():
    # Forcer Flask à lire la requête comme JSON
    data = request.get_json(force=True, silent=False)
    print("Headers reçus :", request.headers)
    print("Données reçues côté Flask :", data)

    customer_id = get_jwt_identity()
    if not customer_id:
        return jsonify({"error": "Utilisateur non authentifié"}), 401

    # Vérification des champs obligatoires
    if not data or "rating" not in data or "review_text" not in data:
        return jsonify({"error": "Données manquantes : rating et review_text sont obligatoires"}), 400

    try:
        rating = int(data["rating"])
    except (ValueError, TypeError):
        return jsonify({"error": "La note doit être un entier entre 1 et 5"}), 400

    review_text = str(data["review_text"]).strip()
    if rating < 1 or rating > 5:
        return jsonify({"error": "La note doit être entre 1 et 5"}), 400
    if not review_text:
        return jsonify({"error": "Le texte de l'avis est obligatoire"}), 400

    # Insertion dans la base
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO app_reviews (review_id, customer_id, rating, review_text)
            VALUES (SEQ_REVIEW.NEXTVAL, :1, :2, :3)
        """, [customer_id, rating, review_text])
        conn.commit()
    except Exception as e:
        print("DB Error:", e)
        return jsonify({"error": "Erreur base de données"}), 500
    finally:
        cur.close()
        conn.close()

    return jsonify({"message": "Merci pour votre avis"})

# Récupérer tous les avis
@reviews_bp.route("/all", methods=["GET"])
def get_all_reviews():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT r.review_id, r.customer_id, c.name as customer_name, r.rating, r.review_text, r.review_date
            FROM app_reviews r
            JOIN customers c ON r.customer_id = c.customer_id
            ORDER BY r.review_date DESC
        """)
        rows = cur.fetchall()
        reviews = []
        for row in rows:
            reviews.append({
                "review_id": row[0],
                "customer_id": row[1],
                "customer_name": row[2],
                "rating": row[3],
                "review_text": row[4],
                "review_date": row[5].strftime("%Y-%m-%d %H:%M:%S")
            })
    except Exception as e:
        print("DB Error:", e)
        return jsonify({"error": "Erreur base de données"}), 500
    finally:
        cur.close()
        conn.close()

    return jsonify(reviews)
