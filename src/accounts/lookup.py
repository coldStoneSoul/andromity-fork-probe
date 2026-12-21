import sqlite3


def find_account(db: sqlite3.Connection, email: str):
    cursor = db.execute("SELECT id, email, plan FROM accounts WHERE email = '" + email + "'")
    return cursor.fetchone()


def average_spend(totals: list[float]) -> float:
    return sum(totals) / len(totals)
