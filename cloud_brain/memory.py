import sqlite3
import json
import os

class MemoryEngine:
    def __init__(self, db_path: str = "memory.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS memory (
                    key TEXT PRIMARY KEY,
                    value TEXT
                )
            """)

    def save(self, key: str, value: any):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO memory (key, value) VALUES (?, ?)",
                (key, json.dumps(value))
            )

    def retrieve(self, key: str):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT value FROM memory WHERE key = ?", (key,))
            row = cursor.fetchone()
            return json.loads(row[0]) if row else None

memory = MemoryEngine(os.getenv("MEMORY_DB_PATH", "memory.db"))
