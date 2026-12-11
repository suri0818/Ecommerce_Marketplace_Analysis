
import pandas as pd
from db_tools import q

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)


# C1: Count products of each website
print("\nC1 - Products by website")

print(q("""
    SELECT s.name AS source, COUNT(*) AS products
    FROM products p
    JOIN sources s ON s.source_id = p.source_id
    GROUP BY s.name
"""))


# C2: Find the latest price of every product
print("\nC2 - Latest product prices")

latest = q("""
    SELECT s.name AS source,
           p.name AS product,
           h.price,
           h.scraped_date
    FROM price_history h
    JOIN products p ON p.product_id = h.product_id
    JOIN sources s ON s.source_id = p.source_id
    WHERE h.scraped_date = (
        SELECT MAX(scraped_date) FROM price_history
    )
    ORDER BY h.price DESC
    LIMIT 10
""")

print(latest)


# C3: Get the price history of one product
print("\nC3 - One product price history")

product = latest.loc[0, "product"]

one_history = q("""
    SELECT h.scraped_date, h.price
    FROM price_history h
    JOIN products p ON p.product_id = h.product_id
    WHERE p.name = ?
    ORDER BY h.scraped_date
""", params=(product,))

print(product)
print(one_history)


# C4: Average price of the website day by day
print("\nC4 - Daily average price")

daily = q("""
    SELECT h.scraped_date,
           s.name AS source,
           ROUND(AVG(h.price), 2) AS avg_price,
           COUNT(*) AS products
    FROM price_history h
    JOIN products p ON p.product_id = h.product_id
    JOIN sources s ON s.source_id = p.source_id
    GROUP BY h.scraped_date, s.name
    ORDER BY h.scraped_date, s.name
""")

print(daily.head(4))
print(daily.tail(4))


# C5: Compare first day with last day
print("\nC5 - Price changes")

dates = q("""
    SELECT DISTINCT scraped_date
    FROM price_history
    ORDER BY scraped_date
""")

dates = dates["scraped_date"].tolist()

first_day, last_day = dates[0], dates[-1]

print("Comparing", first_day, "and", last_day)

drops = q("""
    SELECT s.name AS source,
           p.name AS product,
           a.price AS old_price,
           b.price AS new_price,
           ROUND(
               (b.price - a.price) / a.price * 100, 1
           ) AS change_pct
    FROM price_history a
    JOIN price_history b
        ON b.product_id = a.product_id
    JOIN products p
        ON p.product_id = a.product_id
    JOIN sources s
        ON s.source_id = p.source_id
    WHERE a.scraped_date = ?
      AND b.scraped_date = ?
    ORDER BY change_pct
    LIMIT 8
""", params=(first_day, last_day))

print(drops)


# C6: Find new products
print("\nC6 - New products")

new_products = q("""
    SELECT s.name AS source,
           p.name AS product,
           MIN(h.scraped_date) AS first_seen
    FROM products p
    JOIN sources s ON s.source_id = p.source_id
    JOIN price_history h ON h.product_id = p.product_id
    GROUP BY s.name, p.name
    HAVING MIN(h.scraped_date) >
        (SELECT MIN(scraped_date) FROM price_history)
    ORDER BY first_seen DESC
    LIMIT 5
""")

print(new_products)

how_many = q("""
    SELECT COUNT(*) AS new_products
    FROM (
        SELECT p.product_id
        FROM products p
        JOIN price_history h ON h.product_id = p.product_id
        GROUP BY p.product_id
        HAVING MIN(h.scraped_date) >
            (SELECT MIN(scraped_date) FROM price_history)
    )
""")

print(how_many)


# C7 - Own Query 1: Out-of-stock products on the last day
print("\nC7.1 - Out-of-stock products")

print(q("""
    SELECT p.name AS product
    FROM price_history h
    JOIN products p ON p.product_id = h.product_id
    JOIN sources s ON s.source_id = p.source_id
    WHERE s.name = 'ecommerce'
      AND h.in_stock = 0
      AND h.scraped_date = (
          SELECT MAX(scraped_date) FROM price_history
      )
"""))


# C7 - Own Query 2: Five cheapest products
print("\nC7.2 - Five cheapest products")

print(q("""
    SELECT p.name AS product, h.price
    FROM price_history h
    JOIN products p ON p.product_id = h.product_id
    WHERE h.scraped_date = (
        SELECT MAX(scraped_date) FROM price_history
    )
    ORDER BY h.price ASC
    LIMIT 5
"""))


# C7 - Own Query 3: Lowest, highest and average price
print("\nC7.3 - Price summary")

print(q("""
    SELECT s.name AS source,
           MIN(h.price) AS lowest_price,
           MAX(h.price) AS highest_price,
           ROUND(AVG(h.price), 2) AS average_price
    FROM price_history h
    JOIN products p ON p.product_id = h.product_id
    JOIN sources s ON s.source_id = p.source_id
    WHERE h.scraped_date = (
        SELECT MAX(scraped_date) FROM price_history
    )
    GROUP BY s.name
"""))


# C7 - Own Query 4: Products with price increase above 15%
print("\nC7.4 - Price increased more than 15%")

print(q("""
    SELECT p.name AS product,
           a.price AS old_price,
           b.price AS new_price,
           ROUND(
               (b.price - a.price) / a.price * 100, 1
           ) AS change_pct
    FROM price_history a
    JOIN price_history b ON b.product_id = a.product_id
    JOIN products p ON p.product_id = a.product_id
    WHERE a.scraped_date = (
        SELECT MIN(scraped_date) FROM price_history
    )
    AND b.scraped_date = (
        SELECT MAX(scraped_date) FROM price_history
    )
    AND (b.price - a.price) / a.price > 0.15
"""))
