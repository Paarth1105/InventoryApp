import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path="database/inventory.db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_no TEXT NOT NULL,
            bin_no TEXT NOT NULL,
            rack_no TEXT NOT NULL,
            entry_date TEXT NOT NULL,
            issue_date TEXT DEFAULT NULL
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def add_material(self, o, b, r):
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.conn.execute(
            "INSERT INTO inventory (order_no, bin_no, rack_no, entry_date) VALUES (?, ?, ?, ?)", 
            (o, b, r, date_str)
        )
        self.conn.commit()

    def update_material(self, old_data, new_data):
        # old_data/new_data are tuples: (order, bin, rack)
        query = """UPDATE inventory SET order_no=?, bin_no=?, rack_no=? 
                   WHERE order_no=? AND bin_no=? AND rack_no=? AND issue_date IS NULL"""
        self.conn.execute(query, (*new_data, *old_data))
        self.conn.commit()

    def dispatch_material(self, o, b, r):
        # Marks entry with a timestamp instead of deleting
        issue_ts = datetime.now().strftime("%Y-%m-%d %H:%M")
        query = """UPDATE inventory SET issue_date = ? 
                   WHERE order_no=? AND bin_no=? AND rack_no=? AND issue_date IS NULL"""
        self.conn.execute(query, (issue_ts, o, b, r))
        self.conn.commit()

    def filter_materials(self, order="", bin="", rack=""):
        query = """SELECT order_no, bin_no, rack_no FROM inventory 
                   WHERE order_no LIKE ? AND bin_no LIKE ? AND rack_no LIKE ? 
                   AND issue_date IS NULL"""
        cursor = self.conn.execute(query, (f"{order}%", f"{bin}%", f"{rack}%"))
        return cursor.fetchall()

    def get_available(self):
        cursor = self.conn.execute(
            "SELECT order_no, bin_no, rack_no FROM inventory WHERE issue_date IS NULL"
        )
        return cursor.fetchall()