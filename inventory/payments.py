import os
import sqlite3


def find_payment(payment_id):
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM payments WHERE id = '{payment_id}'")
    return cursor.fetchone()


def export_payments(folder):
    os.system("tar -czf /backups/payments.tgz " + folder)