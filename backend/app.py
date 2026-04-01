# app.py — Flask REST API for auth + profile management

import uuid
import bcrypt
from flask import Flask, request, jsonify
from flask_cors import CORS

from mysql_db import get_connection
from mongo_db import profiles
from redis_client import set_token, get_email, delete_token

app = Flask(__name__)
CORS(app)

@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


# ─────────────────────────────────────────
# Helper: extract and validate token
# ─────────────────────────────────────────
def get_current_user():
    """Read Authorization header → return email or None."""
    token = request.headers.get("Authorization")
    if not token:
        return None
    return get_email(token)


# ─────────────────────────────────────────
# POST /register
# ─────────────────────────────────────────
@app.route("/register", methods=["POST"])
def register():
    data     = request.get_json()
    email    = (data.get("email") or "").strip().lower()
    password = (data.get("password") or "").strip()

    if not email or not password:
        return jsonify({"error": "Email and password are required."}), 400
    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters."}), 400

    # Hash password with bcrypt
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # Check duplicate email — prepared statement
            cur.execute("SELECT id FROM users WHERE email = %s", (email,))
            if cur.fetchone():
                return jsonify({"error": "Email already registered."}), 409

            # Insert new user — prepared statement
            cur.execute(
                "INSERT INTO users (email, password) VALUES (%s, %s)",
                (email, hashed),
            )
    finally:
        conn.close()

    return jsonify({"message": "Registration successful!"}), 201


# ─────────────────────────────────────────
# POST /login
# ─────────────────────────────────────────
@app.route("/login", methods=["POST"])
def login():
    data     = request.get_json()
    email    = (data.get("email") or "").strip().lower()
    password = (data.get("password") or "").strip()

    if not email or not password:
        return jsonify({"error": "Email and password are required."}), 400

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT password FROM users WHERE email = %s", (email,))
            row = cur.fetchone()
    finally:
        conn.close()

    if not row or not bcrypt.checkpw(password.encode(), row["password"].encode()):
        return jsonify({"error": "Invalid email or password."}), 401

    # Generate UUID token and store in Redis
    token = str(uuid.uuid4())
    set_token(token, email)

    return jsonify({"token": token}), 200


# ─────────────────────────────────────────
# GET /profile  — fetch profile
# ─────────────────────────────────────────
@app.route("/profile", methods=["GET"])
def get_profile():
    email = get_current_user()
    if not email:
        return jsonify({"error": "Unauthorized. Please login again."}), 401

    doc = profiles.find_one({"email": email}, {"_id": 0})
    if not doc:
        return jsonify({"profile": None}), 404

    return jsonify({"profile": doc}), 200


# ─────────────────────────────────────────
# POST /profile  — create / update profile
# ─────────────────────────────────────────
@app.route("/profile", methods=["POST"])
def save_profile():
    email = get_current_user()
    if not email:
        return jsonify({"error": "Unauthorized. Please login again."}), 401

    data = request.get_json()
    age     = data.get("age")
    dob     = (data.get("dob") or "").strip()
    contact = (data.get("contact") or "").strip()

    if not age or not dob or not contact:
        return jsonify({"error": "All profile fields are required."}), 400

    # Upsert into MongoDB
    profiles.update_one(
        {"email": email},
        {"$set": {"email": email, "age": age, "dob": dob, "contact": contact}},
        upsert=True,
    )

    return jsonify({"message": "Profile saved successfully!"}), 200


# ─────────────────────────────────────────
# POST /logout  — invalidate token
# ─────────────────────────────────────────
@app.route("/logout", methods=["POST"])
def logout():
    token = request.headers.get("Authorization")
    if token:
        delete_token(token)
    return jsonify({"message": "Logged out."}), 200


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000, use_reloader=False)
