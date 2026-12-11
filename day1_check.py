
from db_tools import q
from standardise import SITES, load_site


# Check 1: Website count
sources_in_db = q(
    "SELECT COUNT(*) AS n FROM sources"
).loc[0, "n"]

assert sources_in_db == len(SITES), (
    "The number of websites in the database is wrong"
)


# Check 2: Products without price history
orphans = q("""
    SELECT COUNT(*) AS n
    FROM products p
    WHERE NOT EXISTS (
        SELECT 1
        FROM price_history h
        WHERE h.product_id = p.product_id
    )
""").loc[0, "n"]

assert orphans == 0, (
    "Some products have no price history"
)


# Check 3: Compare database prices with real CSV prices
for source in SITES:

    real = load_site(source)[
        ["product_name", "price"]
    ]

    in_db = q("""
        SELECT p.name AS product_name,
               h.price AS db_price
        FROM price_history h
        JOIN products p
            ON p.product_id = h.product_id
        JOIN sources s
            ON s.source_id = p.source_id
        WHERE s.name = ?
          AND h.scraped_date = (
              SELECT MAX(scraped_date)
              FROM price_history
          )
    """, params=(source,))

    check = real.merge(
        in_db,
        on="product_name"
    )

    assert len(check) == len(real), (
        f"{source}: Some products are missing from the database"
    )

    assert (
        (check["price"] - check["db_price"]).abs() < 0.01
    ).all(), (
        f"{source}: Prices do not match"
    )

    print(
        source,
        "matches your real snapshot:",
        len(check),
        "products"
    )


print("Day 1 checks passed")
