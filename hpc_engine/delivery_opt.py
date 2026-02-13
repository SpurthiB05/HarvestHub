import sqlite3

def get_delivery_plan():
    conn = sqlite3.connect("harvesthub.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT location, COUNT(*)
    FROM orders
    GROUP BY location
    """)

    result = cursor.fetchall()
    conn.close()

    return [{"location":r[0], "orders":r[1]} for r in result]
