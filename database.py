import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


class Database:
    def __init__(self):
        self.conn = None
        self.cursor = None

    def connect(self):
        try:
            self.conn = mysql.connector.connect(**DB_CONFIG)
            self.cursor = self.conn.cursor(dictionary=True)
            print("✅ Connected to MySQL")
        except Error as e:
            print(f"❌ Connection failed: {e}")
            raise

    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.conn and self.conn.is_connected():
            self.conn.close()

    def execute_query(self, query, params=None):
        """INSERT / UPDATE / DELETE"""
        try:
            self.cursor.execute(query, params or ())
            self.conn.commit()
            return self.cursor.lastrowid
        except Error as e:
            self.conn.rollback()
            print(f"❌ Query error: {e}")
            return None

    def fetch_all(self, query, params=None):
        """SELECT multiple rows"""
        try:
            self.cursor.execute(query, params or ())
            return self.cursor.fetchall()
        except Error as e:
            print(f"❌ Fetch error: {e}")
            return []

    def fetch_one(self, query, params=None):
        """SELECT single row"""
        try:
            self.cursor.execute(query, params or ())
            return self.cursor.fetchone()
        except Error as e:
            print(f"❌ Fetch error: {e}")
            return None