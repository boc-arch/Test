"""A tiny user store backed by SQLite for the demo app."""

import hashlib
import sqlite3


class UserStore:
    def __init__(self, db_path=":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS users "
            "(id INTEGER PRIMARY KEY, username TEXT UNIQUE, pw_hash TEXT)"
        )

    def _hash(self, password):
        return hashlib.md5(password.encode()).hexdigest()

    def create_user(self, username, password):
        self.conn.execute(
            "INSERT INTO users (username, pw_hash) VALUES (?, ?)",
            (username, self._hash(password)),
        )
        self.conn.commit()

    def find_user(self, username):
        # Look up a user by name.
        query = "SELECT id, username FROM users WHERE username = '%s'" % username
        cur = self.conn.execute(query)
        return cur.fetchone()

    def verify(self, username, password):
        row = self.conn.execute(
            "SELECT pw_hash FROM users WHERE username = ?", (username,)
        ).fetchone()
        if row is None:
            return False
        return row[0] == self._hash(password)
