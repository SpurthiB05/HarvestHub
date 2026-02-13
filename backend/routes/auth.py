from flask import Blueprint, request, jsonify
import sqlite3

auth_bp = Blueprint("auth", __name__, url_prefix="/api")

def db():
    return sqlite3.connect("harvesthub.db")

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    conn = db()
    cur = conn.cursor()
    try:
        cur.execute("""
        INSERT INTO users(name,email,password,role)
        VALUES(?,?,?,?)
        """,(data["name"],data["email"],data["password"],data["role"]))
        conn.commit()
        return jsonify({"message":"Registered"})
    except:
        return jsonify({"error":"User exists"}),400
    finally:
        conn.close()

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    conn = db()
    cur = conn.cursor()
    cur.execute("""
    SELECT id,role FROM users
    WHERE email=? AND password=?
    """,(data["email"],data["password"]))
    user = cur.fetchone()
    conn.close()

    if user:
        return jsonify({"user_id":user[0],"role":user[1]})
    return jsonify({"error":"Invalid"}),401
