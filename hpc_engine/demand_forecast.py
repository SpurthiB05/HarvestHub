import sqlite3

def get_admin_analytics():
    conn = sqlite3.connect("harvesthub.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM orders")
    total_orders = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM crops")
    total_crops = cursor.fetchone()[0]

    conn.close()

    return {
        "total_orders": total_orders,
        "total_crops": total_crops
    }
