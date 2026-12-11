
import sqlite3
import pandas as pd

DB_FILE = "prices.db"


def get_conn():
    """Open the database connection."""

    conn = sqlite3.connect(DB_FILE)

    # Enable foreign key support
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def q(sql, params=None):
    """Run a SELECT query and return a pandas DataFrame."""

    conn = get_conn()

    try:
        return pd.read_sql_query(
            sql,
            conn,
            params=params
        )
    finally:
        conn.close()
