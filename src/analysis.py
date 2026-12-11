
import pandas as pd
from pathlib import Path

# ----------------------------------
# 1. Project paths
# ----------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_DIR / "data" / "processed" / "products_clean.csv"

OUTPUT_DIR = PROJECT_DIR / "reports" / "insights"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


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
        raise ValueError(f"Missing columns: {missing_columns}")

    print("Dataset loaded successfully!")
    print("Dataset shape:", df.shape)

    return df


# ----------------------------------
# 3. Overall product analysis
# ----------------------------------

def overall_analysis(df):

    print("\n========== OVERALL ANALYSIS ==========")

    total_products = len(df)

    average_price = df["price"].mean()

    average_rating = df["rating"].mean()

    highest_price = df["price"].max()

    lowest_price = df["price"].min()

    print("Total products:", total_products)
    print("Average price:", round(average_price, 2))
    print("Average rating:", round(average_rating, 2))
    print("Highest price:", round(highest_price, 2))
    print("Lowest price:", round(lowest_price, 2))


# ----------------------------------
# 4. Category-wise product analysis
# ----------------------------------

def category_analysis(df):

    print("\n========== CATEGORY ANALYSIS ==========")

    category_summary = (
        df.groupby("category")
        .agg(
            product_count=("product_id", "count"),
            average_price=("price", "mean"),
            average_rating=("rating", "mean")
        )
        .round(2)
        .reset_index()
    )

    print(category_summary.to_string(index=False))

    category_summary.to_csv(
        OUTPUT_DIR / "category_analysis.csv",
        index=False
    )

    return category_summary


# ----------------------------------
# 5. Highest and lowest priced products
# ----------------------------------

def price_analysis(df):

    print("\n========== PRICE ANALYSIS ==========")

    highest_products = (
        df.nlargest(5, "price")
        [["title", "category", "price", "rating"]]
    )

    lowest_products = (
        df.nsmallest(5, "price")
        [["title", "category", "price", "rating"]]
    )

    print("\nTop 5 Expensive Products:")
    print(highest_products.to_string(index=False))

    print("\nTop 5 Budget Products:")
    print(lowest_products.to_string(index=False))

    highest_products.to_csv(
        OUTPUT_DIR / "top_5_expensive_products.csv",
        index=False
    )

    lowest_products.to_csv(
        OUTPUT_DIR / "top_5_budget_products.csv",
        index=False
    )


# ----------------------------------
# 6. Stock availability analysis
# ----------------------------------

def stock_analysis(df):

    print("\n========== STOCK ANALYSIS ==========")

    stock_summary = (
        df["stock"]
        .value_counts()
        .reset_index()
    )

    stock_summary.columns = [
        "stock_status",
        "product_count"
    ]

    stock_summary["percentage"] = (
        stock_summary["product_count"]
        / len(df) * 100
    ).round(2)

    print(stock_summary.to_string(index=False))

    stock_summary.to_csv(
        OUTPUT_DIR / "stock_analysis.csv",
        index=False
    )


# ----------------------------------
# 7. Price and rating relationship
# ----------------------------------

def price_rating_analysis(df):

    print("\n========== PRICE VS RATING ==========")

    correlation = df["price"].corr(df["rating"])

    print("Price and rating correlation:",
          round(correlation, 3))

    if correlation > 0:
        print("Observation: Positive relationship in this dataset.")

    elif correlation < 0:
        print("Observation: Negative relationship in this dataset.")

    else:
        print("Observation: No linear relationship in this dataset.")


# ----------------------------------
# 8. Main execution
# ----------------------------------

def main():

    df = load_data()

    overall_analysis(df)

    category_analysis(df)

    price_analysis(df)

    stock_analysis(df)

    price_rating_analysis(df)

    print("\n================================")
    print("DATA ANALYSIS COMPLETED!")
    print("Reports saved in:", OUTPUT_DIR)
    print("================================")


if __name__ == "__main__":
    main()
