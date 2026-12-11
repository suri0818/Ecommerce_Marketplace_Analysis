
import pandas as pd
import numpy as np
from datetime import date

# Website configuration
SITES = {
    "ecommerce": {
        "file": "data/processed/products_clean.csv",
        "url": "https://scrapifydatalabs.com/playground/static-products",
        "columns": {
            "title": "product_name",
            "price": "price",
            "rating": "rating",
            "stock": "in_stock"
        }
    }
}

# Common columns
STANDARD_COLUMNS = [
    "source",
    "product_name",
    "price",
    "rating",
    "in_stock",
    "scraped_date"
]


def standardise(df, source, column_map):
    """Convert website data into a common format."""

    df = df.rename(columns=column_map).copy()

    for column in ["rating", "in_stock"]:
        if column not in df.columns:
            df[column] = None

    if "scraped_at" in df.columns:
        df["scraped_date"] = (
            pd.to_datetime(df["scraped_at"], utc=True)
            .dt.strftime("%Y-%m-%d")
        )
    else:
        df["scraped_date"] = date.today().isoformat()

    # Convert price into numeric format
    df["price"] = pd.to_numeric(
        df["price"].astype(str).str.replace(
            r"[^0-9.]", "", regex=True
        ),
        errors="coerce"
    )

    df["product_name"] = (
        df["product_name"].astype(str).str.strip()
    )

    # Preserve decimal ratings
    df["rating"] = pd.to_numeric(
        df["rating"], errors="coerce"
    )

    # Convert stock status into True or False
    stock_values = (
        df["in_stock"].astype(str).str.strip().str.lower()
    )

    df["in_stock"] = stock_values.map({
        "in stock": True,
        "out of stock": False,
        "true": True,
        "false": False
    })

    df["source"] = source

    df = df.dropna(
        subset=["product_name", "price"]
    )

    df = df[
        (df["product_name"] != "") &
        (df["price"] > 0)
    ]

    df = df.drop_duplicates(
        subset="product_name"
    )

    return df[STANDARD_COLUMNS].reset_index(drop=True)


def load_site(source):
    """Read and standardise one website's CSV file."""

    site = SITES[source]

    df = pd.read_csv(site["file"])

    return standardise(
        df,
        source,
        site["columns"]
    )


def simulate_history(snapshot, days=14, seed=1):
    """Build 14 days of price history ending with the real snapshot."""

    rng = np.random.default_rng(seed)
    n = len(snapshot)

    last_day = pd.to_datetime(snapshot["scraped_date"].iloc[0])

    dates = [
        (last_day - pd.Timedelta(days=d)).strftime("%Y-%m-%d")
        for d in range(days - 1, -1, -1)
    ]

    # Small random price movements
    moves = (
        rng.normal(0, 0.02, size=(n, days))
        * (rng.random((n, days)) < 0.08)
    )

    walk = np.cumsum(moves, axis=1)
    factor = np.exp(walk - walk[:, [-1]])

    # Permanent price drops
    for i in rng.choice(n, size=n // 10, replace=False):
        factor[i, :rng.integers(4, days - 1)] *= (
            1 / (1 - rng.uniform(0.10, 0.30))
        )

    # Permanent price rises
    for i in rng.choice(n, size=n // 20, replace=False):
        factor[i, :rng.integers(4, days - 1)] *= (
            1 / (1 + rng.uniform(0.10, 0.25))
        )

    # New products
    first_day = np.zeros(n, dtype=int)

    for i in rng.choice(n, size=n // 20, replace=False):
        first_day[i] = rng.integers(5, days - 1)

    frames = []

    for d, date_text in enumerate(dates):
        day = snapshot.copy()

        day["price"] = (
            snapshot["price"].to_numpy() * factor[:, d]
        ).round(2)

        day["scraped_date"] = date_text

        frames.append(day[first_day <= d])

    return pd.concat(frames, ignore_index=True)
