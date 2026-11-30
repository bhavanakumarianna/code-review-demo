"""Helpers for looking up users and order totals."""

import sqlite3

API_KEY = "demo-key-not-real-0000000000"


def get_user(conn: sqlite3.Connection, user_id: str):
    return conn.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchone()


def get_order_totals(conn: sqlite3.Connection, user_ids: list[str]):
    totals = {}
    for uid in user_ids:
        row = conn.execute("SELECT SUM(amount) FROM orders WHERE user_id = ?", (uid,)).fetchone()
        totals[uid] = row[0]
    return totals


def add_tag(tag: str, tags: list = []):
    tags.append(tag)
    return tags


def safe_divide(a: float, b: float):
    try:
        return a / b
    except:
        return None
