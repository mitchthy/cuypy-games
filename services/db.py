import mysql.connector

db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='waroong_mini'
)

def insert_item(code, name, stock, price):
    cursor = db.cursor()
    cursor.execute("INSERT INTO barang (code, name, stock, price) VALUES (%s, %s, %s, %s)", (code, name, stock, price))
    db.commit()
    if cursor._rowcount > 0:
        print("item added successfully")
    else:
        print("failed to add item")

def fetch_items():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM barang")
    return cursor.fetchall()