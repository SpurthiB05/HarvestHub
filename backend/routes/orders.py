from flask import Blueprint, request, jsonify
import sqlite3

orders_bp = Blueprint("orders", __name__, url_prefix="/api")

def db():
    return sqlite3.connect("harvesthub.db")

@orders_bp.route("/add-order", methods=["POST"])
def add_order():
    data = request.json
    conn = db()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO orders(buyer_id,crop_id,location)
    VALUES(?,?,?)
    """,(data["buyer_id"],data["crop_id"],data["location"]))

    conn.commit()
    conn.close()
    return jsonify({"message":"Order placed"})
