import sqlite3

conn = sqlite3.connect("harvesthub.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT UNIQUE,
password TEXT,
role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS crops(
id INTEGER PRIMARY KEY AUTOINCREMENT,
farmer_id INTEGER,
crop_name TEXT,
price REAL,
quantity REAL,
location TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
id INTEGER PRIMARY KEY AUTOINCREMENT,
buyer_id INTEGER,
crop_id INTEGER,
location TEXT
)
""")

conn.commit()
conn.close()
print("Database Initialized")
