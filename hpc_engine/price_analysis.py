import sqlite3

def get_price_analysis():
    conn = sqlite3.connect("harvesthub.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT location, AVG(price)
    FROM crops
    GROUP BY location
    """)

    result = cursor.fetchall()
    conn.close()

    return [{"location":r[0], "avg_price":r[1]} for r in result]
