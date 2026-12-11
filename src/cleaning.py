
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_DIR / "data" / "raw" / "products_raw.csv"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "products_clean.csv"


def clean_data():

    print("Loading raw dataset...")

    df = pd.read_csv(INPUT_FILE)

    print("Original dataset shape:", df.shape)

    # Remove extra spaces from text columns
    text_columns = [
        "product_id",
        "title",
        "price",
        "category",
        "stock"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert price into numeric format
    df["price"] = pd.to_numeric(
        df["price"]
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    # Convert rating into numeric format
    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )

    # Standardize stock values
    df["stock"] = df["stock"].str.lower().map({
        "in stock": "In Stock",
        "out of stock": "Out of Stock"
    })

    # Convert scraped timestamp
    df["scraped_at"] = pd.to_datetime(
        df["scraped_at"],
        utc=True,
        errors="coerce"
    )

    # Validate required fields
    required_columns = [
        "product_id",
        "title",
        "price",
        "rating",
        "category",
        "stock",
        "scraped_at"
    ]

    missing_values = df[required_columns].isna().sum()

    print("\nMissing values after cleaning:")
    print(missing_values)

    if missing_values.any():
        raise ValueError(
            "Missing or invalid values detected. "
            "Check the source data before continuing."
        )

    if df["product_id"].duplicated().any():
        raise ValueError("Duplicate product IDs detected.")

    # Save cleaned dataset
    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nData cleaning completed successfully!")
    print("Cleaned dataset shape:", df.shape)
    print("Saved file:", OUTPUT_FILE)

    print("\nCleaned data preview:")
    print(df.head().to_string(index=False))

    print("\nFinal data types:")
    print(df.dtypes)


if __name__ == "__main__":
    clean_data()
