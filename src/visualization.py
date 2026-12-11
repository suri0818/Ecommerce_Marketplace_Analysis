
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ----------------------------------
# 1. Project paths
# ----------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "products_clean.csv"
)

CHART_DIR = (
    PROJECT_DIR
    / "reports"
    / "charts"
)

CHART_DIR.mkdir(parents=True, exist_ok=True)


# ----------------------------------
# 2. Load cleaned dataset
# ----------------------------------

def load_data():

    print("Loading cleaned dataset...")

    df = pd.read_csv(INPUT_FILE)

    if df.empty:
        raise ValueError("Dataset is empty.")

    required_columns = [
        "product_id",
        "title",
        "price",
        "rating",
        "category",
        "stock"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    df["rating"] = pd.to_numeric(
        df["rating"], errors="coerce"
    )

    df = df.dropna(
        subset=["price", "rating", "category", "stock"]
    )

    if df.empty:
        raise ValueError("No valid data available for charts.")

    print("Dataset loaded successfully!")
    print("Total products:", len(df))

    return df


# ----------------------------------
# 3. Products count by category
# ----------------------------------

def category_count_chart(df):

    category_counts = df["category"].value_counts()

    plt.figure(figsize=(10, 6))

    category_counts.plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Number of Products by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Products")
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "products_by_category.png",
        dpi=300
    )

    plt.close()

    print("Category count chart saved!")


# ----------------------------------
# 4. Average price by category
# ----------------------------------

def average_price_chart(df):

    average_prices = (
        df.groupby("category")["price"]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    average_prices.plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Average Product Price by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Price ($)")
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "average_price_by_category.png",
        dpi=300
    )

    plt.close()

    print("Average price chart saved!")


# ----------------------------------
# 5. Average rating by category
# ----------------------------------

def average_rating_chart(df):

    average_ratings = (
        df.groupby("category")["rating"]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    average_ratings.plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Average Product Rating by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Rating")
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "average_rating_by_category.png",
        dpi=300
    )

    plt.close()

    print("Average rating chart saved!")


# ----------------------------------
# 6. Stock availability chart
# ----------------------------------

def stock_chart(df):

    stock_counts = df["stock"].value_counts()

    plt.figure(figsize=(7, 7))

    stock_counts.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Product Stock Availability")
    plt.ylabel("")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "stock_availability.png",
        dpi=300
    )

    plt.close()

    print("Stock availability chart saved!")


# ----------------------------------
# 7. Price vs rating scatter plot
# ----------------------------------

def price_rating_chart(df):

    plt.figure(figsize=(9, 6))

    plt.scatter(
        df["price"],
        df["rating"],
        edgecolors="black"
    )

    plt.title("Product Price vs Rating")
    plt.xlabel("Price ($)")
    plt.ylabel("Rating")
    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "price_vs_rating.png",
        dpi=300
    )

    plt.close()

    print("Price vs rating chart saved!")


# ----------------------------------
# 8. Main execution
# ----------------------------------

def main():

    df = load_data()

    print("\nCreating visualizations...")

    category_count_chart(df)

    average_price_chart(df)

    average_rating_chart(df)

    stock_chart(df)

    price_rating_chart(df)

    print("\n================================")
    print("ALL CHARTS CREATED SUCCESSFULLY!")
    print("Charts saved in:", CHART_DIR)
    print("================================")


if __name__ == "__main__":
    main()
