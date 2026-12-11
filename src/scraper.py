
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from datetime import datetime, timezone

# ---------------------------------
# 1. Website configuration
# ---------------------------------

URL = "https://scrapifydatalabs.com/playground/static-products"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
}

# ---------------------------------
# 2. Project folder configuration
# ---------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = RAW_DIR / "products_raw.csv"

# ---------------------------------
# 3. Website request
# ---------------------------------

def fetch_page(url):

    print("Connecting to website...")

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    print("Website connected successfully!")
    print("Status code:", response.status_code)

    return response.text

# ---------------------------------
# 4. Extract product information
# ---------------------------------

def scrape_products(html):

    soup = BeautifulSoup(html, "html.parser")

    cards = soup.select(".product-card")

    print("Product cards found:", len(cards))

    if not cards:
        raise ValueError(
            "No product cards found. "
            "Check the HTML response and page structure."
        )

    products = []

    scraped_time = datetime.now(timezone.utc).isoformat()

    for card in cards:

        title = card.select_one(".product-title")
        price = card.select_one(".product-price")
        rating = card.select_one(".product-rating")
        category = card.select_one(".product-category")
        stock = card.select_one(".product-stock")

        product = {
            "product_id": card.get("data-product-id"),

            "title": (
                title.get_text(strip=True)
                if title else None
            ),

            "price": (
                price.get_text(strip=True)
                if price else None
            ),

            "rating": (
                rating.get("data-rating")
                if rating else None
            ),

            "category": (
                category.get_text(strip=True)
                if category else None
            ),

            "stock": (
                stock.get_text(strip=True)
                if stock else None
            ),

            "scraped_at": scraped_time
        }

        products.append(product)

    return products

# ---------------------------------
# 5. Validate product data
# ---------------------------------

def validate_data(df):

    if df.empty:
        raise ValueError("No product data collected.")

    if df["product_id"].isna().any():
        raise ValueError("Missing product IDs found.")

    if df["product_id"].duplicated().any():
        raise ValueError("Duplicate product IDs found.")

    if df["title"].isna().any():
        raise ValueError("Missing product titles found.")

    print("\nData validation successful!")

# ---------------------------------
# 6. Save data into CSV
# ---------------------------------

def save_data(products):

    df = pd.DataFrame(products)

    validate_data(df)

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nScraping completed successfully!")
    print("Total products:", len(df))
    print("Total columns:", len(df.columns))
    print("Saved file:", OUTPUT_FILE)

    print("\nProduct data preview:")
    print(df.head().to_string(index=False))

    return df

# ---------------------------------
# 7. Main execution
# ---------------------------------

def main():

    html = fetch_page(URL)

    products = scrape_products(html)

    df = save_data(products)

    print("\nFinal dataset shape:", df.shape)


if __name__ == "__main__":
    main()
