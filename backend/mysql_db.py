# mysql_db.py — MySQL connection using pymysql

import pymysql

def get_connection():
    """Return a new MySQL connection. Update credentials as needed."""
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",          # ← XAMPP default is empty password
        database="auth_app",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )
