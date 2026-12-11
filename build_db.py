
import os
import sqlite3
import numpy as np
import pandas as pd

from db_tools import DB_FILE, get_conn
from standardise import SITES, load_site, simulate_history


# Database schema
SCHEMA = """
CREATE TABLE sources (
    source_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    url TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL REFERENCES sources(source_id),
    name TEXT NOT NULL,
    rating REAL,
    UNIQUE (source_id, name)
);

CREATE TABLE price_history (
    price_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL REFERENCES products(product_id),
    price REAL NOT NULL,
    in_stock INTEGER,
    scraped_date TEXT NOT NULL,
    UNIQUE (product_id, scraped_date)
);

CREATE INDEX idx_history_date
ON price_history(scraped_date);
"""


def create_database():
    """Create an empty database with three tables."""

    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    conn = get_conn()
    conn.executescript(SCHEMA)
    conn.commit()

    return conn


def clean_value(value):
    """Convert pandas and numpy values into Python values."""

    if pd.isna(value):
        return None

    if isinstance(value, (bool, np.bool_)):
        return int(value)

    if isinstance(value, np.integer):
        return int(value)

    if isinstance(value, np.floating):
        return float(value)

    return value


def load_history(conn, history, urls):
    """Insert website, product and price history data."""

    cur = conn.cursor()

    # 1. Insert websites
    for name, url in urls.items():
        cur.execute(
            "INSERT OR IGNORE INTO sources (name, url) VALUES (?, ?)",
            (name, url)
        )

    source_ids = dict(
        cur.execute(
            "SELECT name, source_id FROM sources"
        ).fetchall()
    )

    # 2. Insert products
    products = history.drop_duplicates(
        ["source", "product_name"]
    )

    cur.executemany(
        """
        INSERT OR IGNORE INTO products
        (source_id, name, rating)
        VALUES (?, ?, ?)
        """,
        [
            (
                source_ids[row.source],
                row.product_name,
                clean_value(row.rating)
            )
            for row in products.itertuples()
        ]
    )

    product_ids = {
        (source_id, name): product_id
        for product_id, source_id, name in
        cur.execute(
            "SELECT product_id, source_id, name FROM products"
        ).fetchall()
    }

    # 3. Insert daily price history
    cur.executemany(
        """
        INSERT OR IGNORE INTO price_history
        (product_id, price, in_stock, scraped_date)
        VALUES (?, ?, ?, ?)
        """,
        [
            (
                product_ids[
                    (source_ids[row.source], row.product_name)
                ],
                float(row.price),
                clean_value(row.in_stock),
                row.scraped_date
            )
            for row in history.itertuples()
        ]
    )

    conn.commit()


# Run the complete pipeline
if __name__ == "__main__":

    snapshots = [
        load_site(source)
        for source in SITES
    ]

    history = pd.concat(
        [
            simulate_history(snapshot)
            for snapshot in snapshots
        ],
        ignore_index=True
    )

    print(
        "History rows:",
        len(history),
        "| Days:",
        history["scraped_date"].nunique()
    )

    conn = create_database()

    load_history(
        conn,
        history,
        {
            name: site["url"]
            for name, site in SITES.items()
        }
    )

    # Display table row counts
    for table in ["sources", "products", "price_history"]:

        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"{table}: {count} rows")

    conn.close()
