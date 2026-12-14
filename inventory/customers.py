import sqlite3


def find_customer(name):
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers WHERE name = '%s'" % name)
    return cursor.fetchone()