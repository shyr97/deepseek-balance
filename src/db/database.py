import sqlite3
import logging
from datetime import datetime
from typing import List, Optional
import os

logger = logging.getLogger(__name__)


class DatabaseManager:
    def __init__(self, db_path: str):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_db()

    def init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS balance_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    total_balance REAL NOT NULL,
                    granted_balance REAL NOT NULL,
                    topped_up_balance REAL NOT NULL,
                    currency TEXT NOT NULL,
                    is_available BOOLEAN NOT NULL,
                    timestamp TEXT NOT NULL,
                    change_amount REAL DEFAULT 0,
                    change_type TEXT DEFAULT 'none'
                )
            """)
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_balance_timestamp ON balance_history(timestamp)")
            conn.commit()

    def save_balance(self, balance_data: dict):
        last_balance = self.get_latest_balance()
        change_amount = 0.0
        change_type = "none"

        if last_balance is not None:
            change_amount = balance_data["total_balance"] - last_balance["total_balance"]
            if change_amount > 0:
                change_type = "increase"
            elif change_amount < 0:
                change_type = "decrease"

        if change_type == "none" and last_balance is not None:
            return

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO balance_history 
                (total_balance, granted_balance, topped_up_balance, currency, is_available, timestamp, change_amount, change_type)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                balance_data["total_balance"],
                balance_data["granted_balance"],
                balance_data["topped_up_balance"],
                balance_data["currency"],
                balance_data["is_available"],
                balance_data["timestamp"].isoformat(),
                round(change_amount, 4),
                change_type
            ))
            conn.commit()
            logger.info(f"保存余额记录: {balance_data['total_balance']}, 变化: {change_amount}")

    def get_latest_balance(self) -> Optional[dict]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT total_balance, granted_balance, topped_up_balance, currency, is_available, timestamp
                FROM balance_history 
                ORDER BY timestamp DESC LIMIT 1
            """)
            row = cursor.fetchone()
            if row:
                return {
                    "total_balance": row[0],
                    "granted_balance": row[1],
                    "topped_up_balance": row[2],
                    "currency": row[3],
                    "is_available": bool(row[4]),
                    "timestamp": datetime.fromisoformat(row[5])
                }
            return None

    def get_balance_history(self, start_time: Optional[datetime] = None, end_time: Optional[datetime] = None) -> List[dict]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            query = "SELECT total_balance, granted_balance, topped_up_balance, currency, is_available, timestamp, change_amount, change_type FROM balance_history"
            params = []

            conditions = []
            if start_time:
                conditions.append("timestamp >= ?")
                params.append(start_time.isoformat())
            if end_time:
                conditions.append("timestamp <= ?")
                params.append(end_time.isoformat())

            if conditions:
                query += " WHERE " + " AND ".join(conditions)

            query += " ORDER BY timestamp DESC"

            cursor.execute(query, params)
            rows = cursor.fetchall()

            return [
                {
                    "total_balance": row[0],
                    "granted_balance": row[1],
                    "topped_up_balance": row[2],
                    "currency": row[3],
                    "is_available": bool(row[4]),
                    "timestamp": datetime.fromisoformat(row[5]),
                    "change_amount": row[6],
                    "change_type": row[7]
                }
                for row in rows
            ]

    def get_balance_changes(self) -> List[dict]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT total_balance, change_amount, change_type, timestamp
                FROM balance_history 
                WHERE change_type != 'none'
                ORDER BY timestamp DESC
            """)
            rows = cursor.fetchall()

            return [
                {
                    "total_balance": row[0],
                    "change_amount": row[1],
                    "change_type": row[2],
                    "timestamp": datetime.fromisoformat(row[3])
                }
                for row in rows
            ]
