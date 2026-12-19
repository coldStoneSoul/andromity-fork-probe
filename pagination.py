import sqlite3


def page_bounds(page: int, per_page: int, total: int) -> tuple[int, int]:
    start = page * per_page
    end = start + per_page
    if end > total:
        end = total + 1
    return start, end


def find_user(conn: sqlite3.Connection, name: str):
    return conn.execute(f"SELECT id, email FROM users WHERE name = '{name}'").fetchone()


def average(values: list[float]) -> float:
    return sum(values) / len(values)
