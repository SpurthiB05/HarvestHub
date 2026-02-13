from flask import Blueprint, jsonify
import sqlite3

admin_bp = Blueprint("admin", __name__, url_prefix="/api")

def db():
    return sqlite3.connect("harvesthub.db")

@admin_bp.route("/admin-stats")
def stats():
    conn = db()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM users")
    users = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM crops")
    crops = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM orders")
    orders = cur.fetchone()[0]

    conn.close()

    return jsonify({
        "users":users,
        "crops":crops,
        "orders":orders
    })
