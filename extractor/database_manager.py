# database_manager.py
# Author: William Richmond
# Date: 2024-12-11
# Class: CYBR-260-45
# Assignment: Anchor Tag Extractor - Database Manager Module
# Description: Manages SQLite database operations.
# Revised on: 2024-12-11

import sqlite3
from datetime import datetime, timezone


class DatabaseManager:
    """Manage one GUI-thread SQLite connection; callers explicitly close it."""

    def __init__(self, db_name='hyperlinks_storage.db'):
        self.db_name = db_name
        self.conn = None

    def initialize_database(self):
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_name)
        with self.conn:
            self.conn.execute('CREATE TABLE IF NOT EXISTS storage (curtime TEXT, line TEXT)')

    def insert_lines(self, lines):
        self.initialize_database()
        timestamp = datetime.now(timezone.utc).isoformat()
        with self.conn:
            self.conn.executemany('INSERT INTO storage (curtime, line) VALUES (?, ?)',
                                  [(timestamp, line) for line in lines])

    def insert_into_database(self, line):
        self.insert_lines([line])

    def close(self):
        if self.conn is not None:
            self.conn.close()
            self.conn = None
