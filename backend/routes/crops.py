from flask import Blueprint, request, jsonify
import sqlite3

crops_bp = Blueprint("crops", __name__, url_prefix="/api")

def db():
    return sqlite3.connect("harvesthub.db")

@crops_bp.route("/add-crop", methods=["POST"])
def add_crop():
    data = request.json
    conn = db()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO crops(farmer_id,crop_name,price,quantity,location)
    VALUES(?,?,?,?,?)
    """,(data["farmer_id"],data["crop"],data["price"],data["quantity"],data["location"]))

    conn.commit()
    conn.close()
    return jsonify({"message":"Crop added"})

@crops_bp.route("/all-crops")
def all_crops():
    conn = db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM crops")
    rows = cur.fetchall()
    conn.close()

    crops = []
    for r in rows:
        crops.append({
            "id":r[0],
            "crop":r[2],
            "price":r[3],
            "quantity":r[4],
            "location":r[5]
        })

    return jsonify(crops)
